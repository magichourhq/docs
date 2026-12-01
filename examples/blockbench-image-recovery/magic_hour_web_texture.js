let recoverAction;
let recovering = false;

async function recoverTexture(projectId, code) {
    const project = Project;
    if (!project) return;
    const name = "Magic Hour - " + projectId + ".png";
    if (Texture.all.some(texture => texture.name === name)) {
        Blockbench.showQuickMessage("This Magic Hour texture is already in the model.");
        return;
    }

    recovering = true;
    let url;
    try {
        const response = await fetch("/magic-hour/texture", {
            method: "POST",
            headers: { "Content-Type": "application/json", "X-Magic-Hour-Code": code },
            body: JSON.stringify({ project_id: projectId })
        });
        if (!response.ok || response.headers.get("Content-Type") !== "image/png") {
            throw new Error("Texture recovery failed");
        }
        const blob = await response.blob();
        url = URL.createObjectURL(blob);
        const image = new Image();
        image.src = url;
        await image.decode();
        const data = await new Promise((resolve, reject) => {
            const reader = new FileReader();
            reader.onload = () => resolve(reader.result);
            reader.onerror = reject;
            reader.readAsDataURL(blob);
        });
        if (Project !== project) {
            Blockbench.showQuickMessage("Reopen the original model to add the texture.");
            return;
        }
        new Texture({ name }).fromDataURL(data).add(true);
        Blockbench.showQuickMessage("Magic Hour texture added.");
    } catch {
        Blockbench.showMessageBox({
            title: "Recover Magic Hour Texture",
            message: "Check the local recovery code, your Magic Hour CLI sign-in and that the project has one completed PNG."
        });
    } finally {
        if (url) URL.revokeObjectURL(url);
        recovering = false;
    }
}

Plugin.register("magic_hour_web_texture", {
    title: "Magic Hour Texture Recovery",
    author: "Magic Hour",
    description: "Recover a completed Magic Hour PNG in a locally hosted Blockbench editor.",
    icon: "image",
    version: "1.0.0",
    min_version: "5.2.4",
    variant: "web",
    onload() {
        recoverAction = new Action("recover_magic_hour_web_texture", {
            name: "Recover Magic Hour Texture",
            icon: "image",
            condition: () => location.origin.startsWith("http://127.0.0.1:") && Boolean(Project) && !recovering,
            click() {
                new Dialog({
                    id: "magic_hour_web_texture_project",
                    title: "Recover Magic Hour Texture",
                    form: {
                        projectId: { label: "Magic Hour project ID", type: "text" },
                        code: { label: "Local recovery code", type: "text" }
                    },
                    onConfirm({ projectId, code }) {
                        const id = projectId.trim();
                        if (!/^[A-Za-z0-9][A-Za-z0-9_-]{0,127}$/.test(id) || !code.trim()) {
                            Blockbench.showQuickMessage("Enter the completed project ID and local recovery code.");
                            return false;
                        }
                        void recoverTexture(id, code.trim());
                    }
                }).show();
            }
        });
        MenuBar.addAction(recoverAction, "file");
    },
    onunload() {
        recoverAction.delete();
    }
});
