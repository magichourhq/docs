#!/usr/bin/env python3
"""Link one existing Magic Hour shot in an offline FCPXML 1.9 timeline."""

import argparse
import hashlib
import json
import re
import subprocess
import xml.etree.ElementTree as ET
from fractions import Fraction
from pathlib import Path


FRAME_RATE = 24


def probe(path: Path) -> tuple[dict, int, str]:
    result = subprocess.run(
        [
            "ffprobe", "-v", "error", "-protocol_whitelist", "file", "-f", "mov",
            "-threads", "1", "-of", "json", "-show_frames", "-show_streams",
            "-show_format", "-show_entries",
            "frame=best_effort_timestamp:stream=codec_type,codec_tag_string,width,height,"
            "time_base,avg_frame_rate,duration_ts,field_order,sample_aspect_ratio:"
            "stream_tags=timecode:format=format_name:format_tags=timecode",
            str(path),
        ],
        text=True,
        capture_output=True,
        errors="replace",
        check=True,
    )
    if result.stderr:
        raise ValueError(result.stderr.strip())
    data = json.loads(result.stdout)
    streams = data.get("streams", [])
    videos = [stream for stream in streams if stream["codec_type"] == "video"]
    if len(videos) != 1 or any(
        stream["codec_type"] != "video" and stream.get("codec_tag_string") != "tmcd"
        for stream in streams
    ):
        raise ValueError("Use an MP4 or MOV with one video track and no audio or subtitles.")
    if "mov" not in data["format"]["format_name"].split(","):
        raise ValueError("Use MP4 or MOV media.")
    video = videos[0]
    if video.get("field_order") != "progressive" or video.get("sample_aspect_ratio") != "1:1":
        raise ValueError("Use progressive square-pixel media.")
    rate = Fraction(video["avg_frame_rate"])
    if rate != FRAME_RATE:
        raise ValueError("This handoff requires 24 fps media.")
    frames = data.get("frames", [])
    time_base = Fraction(video["time_base"])
    if not frames or any(
        int(frame["best_effort_timestamp"]) * time_base != index / rate
        for index, frame in enumerate(frames)
    ) or int(video["duration_ts"]) * time_base != len(frames) / rate:
        raise ValueError("Media needs continuous constant-frame-rate timestamps starting at zero.")
    origins = {
        entry["tags"]["timecode"]
        for entry in [data["format"], *streams]
        if "timecode" in entry.get("tags", {})
    }
    if len(origins) > 1:
        raise ValueError("Media has conflicting timecode tags.")
    return video, len(frames), next(iter(origins), "00:00:00:00")


def tc_to_frames(value: str) -> int:
    if not re.fullmatch(r"[0-9]{2}(:[0-9]{2}){3}", value):
        raise ValueError(f"Expected non-drop timecode HH:MM:SS:FF, got {value!r}.")
    hours, minutes, seconds, frames = map(int, value.split(":"))
    if hours >= 24 or minutes >= 60 or seconds >= 60 or frames >= FRAME_RATE:
        raise ValueError(f"Timecode out of range: {value!r}.")
    return ((hours * 60 + minutes) * 60 + seconds) * FRAME_RATE + frames


def frames_to_tc(frames: int) -> str:
    seconds, frame = divmod(frames, FRAME_RATE)
    minutes, second = divmod(seconds, 60)
    hours, minute = divmod(minutes, 60)
    return f"{hours:02}:{minute:02}:{second:02}:{frame:02}"


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for block in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(block)
    return digest.hexdigest()


def export(args: argparse.Namespace) -> None:
    media = args.media.resolve(strict=True)
    if not media.is_file() or media.suffix.lower() not in {".mp4", ".mov"}:
        raise ValueError("Select an existing local MP4 or MOV file.")
    if not re.fullmatch(r"[A-Za-z0-9_-]+", args.asset_id):
        raise ValueError("Use the original Magic Hour project or asset ID.")
    note = args.note.strip()
    if not note or re.search(r"[\x00-\x08\x0b\x0c\x0e-\x1f\ufffe\uffff]", note):
        raise ValueError("Supply a review note with valid XML text.")
    if args.source_in < 0 or args.frames <= 0 or not 0 <= args.note_at < args.frames:
        raise ValueError("Use a nonnegative source in, positive length, and a note inside the cut.")
    video, media_frames, source_tc = probe(media)
    origin = tc_to_frames(source_tc)
    record = tc_to_frames(args.record_in)
    start = origin + args.source_in
    if args.source_in + args.frames > media_frames:
        raise ValueError("Cut extends past the last source frame.")
    if max(origin + media_frames, record + args.frames) >= 86400 * FRAME_RATE:
        raise ValueError("This handoff does not span the 24-hour timecode wrap.")

    def xml_time(frames: int) -> str:
        return f"{Fraction(frames, FRAME_RATE)}s"

    name = f"Magic Hour {args.asset_id}"
    root = ET.Element("fcpxml", version="1.9")
    resources = ET.SubElement(root, "resources")
    ET.SubElement(resources, "format", id="r1", frameDuration=xml_time(1),
                  width=str(video["width"]), height=str(video["height"]))
    asset = ET.SubElement(resources, "asset", id="r2", name=name, format="r1",
                          start=xml_time(origin), duration=xml_time(media_frames),
                          hasVideo="1", hasAudio="0")
    ET.SubElement(asset, "media-rep", kind="original-media", src=media.as_uri())
    event = ET.SubElement(root, "event", name="Magic Hour handoff")
    project = ET.SubElement(event, "project", name=name)
    sequence = ET.SubElement(project, "sequence", format="r1", tcFormat="NDF",
                             tcStart=xml_time(record), duration=xml_time(args.frames))
    clip = ET.SubElement(ET.SubElement(sequence, "spine"), "asset-clip",
                         name=name, ref="r2", offset=xml_time(record),
                         start=xml_time(start), duration=xml_time(args.frames), tcFormat="NDF")
    ET.SubElement(clip, "note").text = note
    ET.SubElement(clip, "marker", start=xml_time(start + args.note_at),
                  duration=xml_time(1), value=note)

    receipt = {
        "magic_hour_asset_id": args.asset_id,
        "original_media": {"filename": media.name, "sha256": sha256(media), "frames": media_frames},
        "frame_rate": str(FRAME_RATE),
        "timecode_format": "NDF",
        "source_start_timecode": source_tc,
        "source_in_frame": args.source_in,
        "source_out_frame_exclusive": args.source_in + args.frames,
        "source_in_timecode": frames_to_tc(start),
        "source_out_timecode_exclusive": frames_to_tc(start + args.frames),
        "record_in_timecode": args.record_in,
        "record_out_timecode_exclusive": frames_to_tc(record + args.frames),
        "duration_frames": args.frames,
        "review": {
            "note": note,
            "source_timecode": frames_to_tc(start + args.note_at),
            "record_timecode": frames_to_tc(record + args.note_at),
        },
    }
    ET.indent(root)
    xml = '<?xml version="1.0" encoding="UTF-8"?>\n<!DOCTYPE fcpxml>\n'
    xml += ET.tostring(root, encoding="unicode") + "\n"
    args.output.mkdir()
    try:
        with (args.output / "handoff.json").open("x", encoding="utf-8") as output:
            json.dump(receipt, output, ensure_ascii=False, indent=2)
            output.write("\n")
        with (args.output / "handoff.fcpxml").open("x", encoding="utf-8") as output:
            output.write(xml)
    except OSError as error:
        raise ValueError(f"{error}. Export may be incomplete. Retry with a new output directory.") from error


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("media", type=Path)
    parser.add_argument("output", type=Path, help="New output directory")
    parser.add_argument("--asset-id", required=True)
    parser.add_argument("--source-in", type=int, default=0, help="Zero-based source frame")
    parser.add_argument("--frames", type=int, required=True, help="Length of the cut in frames")
    parser.add_argument("--record-in", default="01:00:00:00", help="Timeline start in NDF timecode")
    parser.add_argument("--note", required=True)
    parser.add_argument("--note-at", type=int, default=0, help="Note position in frames from the cut in")
    try:
        args = parser.parse_args()
        export(args)
    except FileNotFoundError as error:
        parser.exit(1, f"Missing file or ffprobe: {error.filename}\n")
    except subprocess.CalledProcessError as error:
        parser.exit(1, f"ffprobe could not read the clip: {error.stderr.strip()}\n")
    except (OSError, ValueError, KeyError, ZeroDivisionError) as error:
        parser.exit(1, f"Export failed: {error}\n")


if __name__ == "__main__":
    main()
