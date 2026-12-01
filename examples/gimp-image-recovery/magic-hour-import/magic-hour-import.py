#!/usr/bin/env python3
import subprocess
import sys
from pathlib import Path
from tempfile import TemporaryDirectory

import gi

gi.require_version("Gimp", "3.0")
from gi.repository import Gimp, Gio, GLib, GObject


IMPORT = "plug-in-magic-hour-import"
RECOVER = "plug-in-magic-hour-recover"
IMPORT_TITLE = "Import Magic Hour Result as Layer"
RECOVER_TITLE = "Recover Magic Hour Image as Layer"


def choose_argument(procedure, config, title, argument):
    gi.require_version("GimpUi", "3.0")
    from gi.repository import GimpUi

    GimpUi.init(procedure.get_name())
    dialog = GimpUi.ProcedureDialog.new(procedure, config, title)
    dialog.fill([argument])
    try:
        return dialog.run()
    finally:
        dialog.destroy()


def add_result_layer(procedure, run_mode, image, result, label):
    layer = Gimp.file_load_layer(Gimp.RunMode.NONINTERACTIVE, image, result)
    if layer is None:
        return procedure.new_return_values(
            Gimp.PDBStatusType.EXECUTION_ERROR,
            GLib.Error("GIMP could not open this image."),
        )

    layer.set_name("Magic Hour · " + label)
    if not image.insert_layer(layer, None, 0):
        return procedure.new_return_values(
            Gimp.PDBStatusType.EXECUTION_ERROR,
            GLib.Error("GIMP could not add the image as a layer."),
        )

    if run_mode == Gimp.RunMode.INTERACTIVE:
        Gimp.displays_flush()
    return procedure.new_return_values(Gimp.PDBStatusType.SUCCESS, GLib.Error())


def import_result(procedure, run_mode, image, drawables, config, data):
    if run_mode == Gimp.RunMode.INTERACTIVE and not choose_argument(
        procedure, config, IMPORT_TITLE, "result-file"
    ):
        return procedure.new_return_values(Gimp.PDBStatusType.CANCEL, GLib.Error())

    result = config.get_property("result-file")
    if result is None or not result.is_native():
        return procedure.new_return_values(
            Gimp.PDBStatusType.CALLING_ERROR,
            GLib.Error("Choose a Magic Hour image saved on your computer."),
        )

    return add_result_layer(procedure, run_mode, image, result, result.get_basename())


def recover_result(procedure, run_mode, image, drawables, config, data):
    if run_mode == Gimp.RunMode.INTERACTIVE and not choose_argument(
        procedure, config, RECOVER_TITLE, "project-id"
    ):
        return procedure.new_return_values(Gimp.PDBStatusType.CANCEL, GLib.Error())

    project_id = (config.get_property("project-id") or "").strip()
    if not project_id.isascii() or not project_id.isalnum():
        return procedure.new_return_values(
            Gimp.PDBStatusType.CALLING_ERROR,
            GLib.Error("Enter a completed Magic Hour image project ID."),
        )

    try:
        folder = Path(Gimp.directory()) / "magic-hour-downloads"
        output = folder / (project_id + ".png")
        if not output.is_file():
            folder.mkdir(mode=0o700, exist_ok=True)
            with TemporaryDirectory(prefix=project_id + "-", dir=folder) as staging:
                download = Path(staging) / "image.png"
                subprocess.run(
                    ["mh", "image", "download", project_id, "--output", str(download)],
                    stdin=subprocess.DEVNULL,
                    stdout=subprocess.DEVNULL,
                    stderr=subprocess.DEVNULL,
                    check=True,
                    timeout=90,
                )
                download.replace(output)
    except (OSError, subprocess.SubprocessError):
        return procedure.new_return_values(
            Gimp.PDBStatusType.EXECUTION_ERROR,
            GLib.Error("Magic Hour could not download this image. Check the CLI sign-in and project ID."),
        )

    return add_result_layer(
        procedure, run_mode, image, Gio.File.new_for_path(str(output)), project_id
    )


class MagicHourImport(Gimp.PlugIn):
    def do_query_procedures(self):
        return [IMPORT, RECOVER]

    def do_create_procedure(self, name):
        if name == RECOVER:
            procedure = Gimp.ImageProcedure.new(
                self, name, Gimp.PDBProcType.PLUGIN, recover_result, None
            )
            procedure.set_menu_label(RECOVER_TITLE + "…")
            procedure.set_documentation(
                "Download one completed Magic Hour image into the open project.",
                "Uses the Magic Hour CLI on this computer and adds a new layer.",
                None,
            )
            procedure.add_string_argument(
                "project-id",
                "Image project ID",
                "Enter the ID of a completed Magic Hour image project.",
                "",
                GObject.ParamFlags.READWRITE,
            )
        else:
            procedure = Gimp.ImageProcedure.new(
                self, name, Gimp.PDBProcType.PLUGIN, import_result, None
            )
            procedure.set_menu_label(IMPORT_TITLE + "…")
            procedure.set_documentation(
                "Add a downloaded Magic Hour image to the open project.",
                "The original layers stay editable.",
                None,
            )
            procedure.add_file_argument(
                "result-file",
                "Downloaded image",
                "Choose the image you downloaded from Magic Hour.",
                Gimp.FileChooserAction.OPEN,
                False,
                None,
                GObject.ParamFlags.READWRITE,
            )
        procedure.set_image_types("*")
        procedure.add_menu_path("<Image>/File")
        return procedure


Gimp.main(MagicHourImport.__gtype__, sys.argv)
