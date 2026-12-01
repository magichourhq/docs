extends SceneTree


func _initialize() -> void:
	var args := OS.get_cmdline_user_args()
	if args.size() != 3:
		printerr("Run recover.sh with a completed Magic Hour image project ID.")
		quit(2)
		return

	var image := Image.new()
	var result := image.load(args[1])
	if result != OK:
		printerr("Could not open the PNG returned by Magic Hour. ", error_string(result))
		quit(1)
		return

	var scene_root := Control.new()
	scene_root.name = "MagicHourImage"
	scene_root.set_anchors_and_offsets_preset(Control.PRESET_FULL_RECT)
	scene_root.set_meta("magic_hour_project_id", args[0])

	var preview := TextureRect.new()
	preview.name = "Image"
	preview.texture = ImageTexture.create_from_image(image)
	preview.expand_mode = TextureRect.EXPAND_IGNORE_SIZE
	preview.stretch_mode = TextureRect.STRETCH_KEEP_ASPECT_CENTERED
	scene_root.add_child(preview)
	preview.owner = scene_root
	preview.set_anchors_and_offsets_preset(Control.PRESET_FULL_RECT)

	var scene := PackedScene.new()
	result = scene.pack(scene_root)
	scene_root.free()
	if result == OK:
		result = ResourceSaver.save(scene, args[2], ResourceSaver.FLAG_COMPRESS)
	if result != OK:
		printerr("Could not save the editable Godot scene. ", error_string(result))
		quit(1)
		return

	quit()
