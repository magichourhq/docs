define config.name = "The Print Proof"
define config.window_title = "The Print Proof"
define config.quit_action = Quit(confirm=False)
define config.screen_width = 960
define config.screen_height = 640
define config.save_directory = "MagicHourPrintProof-20261121"

define mira = Character("Mira", color="#bbddff")

image studio = Solid("#102237")
image print proof = "images/magic-hour-source.png"

transform proof_position:
    xalign 0.5
    yalign 0.14
    zoom 0.61

label main_menu:
    return

label start:
    scene studio
    show print proof at proof_position
    mira "Hold the print up to the light. Can you still see the edge of the cobalt bottle?"
    "I stepped back until the bottle was the size it would be on the catalog page. The silhouette still read clearly."
    return
