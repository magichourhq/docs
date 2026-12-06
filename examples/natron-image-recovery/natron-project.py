# Natron Project


def createProject(app):
    reader = app.createReader("[Project]/magic-hour-source.png")
    reader.setScriptName("MagicHourSource")

    writer = app.createWriter("[Project]/composite.png")
    writer.setScriptName("Composite")
    writer.getParam("formatType").setValue(0)
    writer.connectInput(0, reader)

    frames = app.getProjectParam("frameRange")
    frames.setValue(1, 0)
    frames.setValue(1, 1)


if __name__ == "__main__":
    createProject(app)
