import { randomUUID } from 'node:crypto';
import { readFile, writeFile } from 'node:fs/promises';
import { fileURLToPath } from 'node:url';
import { NodeRegistration, graphOutputNode, pluginNodeDefinition } from '@ironclad/rivet-core';
import { createProcessor, loadProjectFromFile } from '@ironclad/rivet-node';

const [source, output] = process.argv.slice(2);
const type = 'magicHourCompletedImage';
const nodeName = 'Magic Hour Completed Image';
const registry = new NodeRegistration().register(graphOutputNode);

registry.registerPlugin({
  id: 'magic-hour',
  name: 'Magic Hour',
  register(register) {
    register(pluginNodeDefinition({
      create() {
        return { id: randomUUID(), type, title: nodeName, visualData: { x: 0, y: 0, width: 260 }, data: {} };
      },
      getInputDefinitions: () => [],
      getOutputDefinitions: () => [{ id: 'image', title: 'PNG', dataType: 'image' }],
      getEditors: () => [],
      getUIData: () => ({ contextMenuTitle: nodeName }),
      getBody: () => 'Load the PNG recovered from a completed Magic Hour project.',
      async process() {
        const data = await readFile(source);
        if (data.subarray(0, 8).toString('hex') !== '89504e470d0a1a0a') {
          throw new Error('Expected a PNG recovered from Magic Hour.');
        }
        return { image: { type: 'image', value: { mediaType: 'image/png', data } } };
      },
    }, nodeName));
  },
});

const projectFile = fileURLToPath(new URL('./magic-hour.rivet-project', import.meta.url));
const project = await loadProjectFromFile(projectFile);
const processor = createProcessor(project, { registry, pluginEnv: {}, openAiKey: '' });
const { image } = await processor.run();
if (image?.type !== 'image' || image.value.mediaType !== 'image/png') {
  throw new Error('Rivet did not return a PNG from Graph Output.');
}
try {
  await writeFile(output, image.value.data, { flag: 'wx', mode: 0o600 });
} catch (error) {
  if (error.code !== 'EEXIST' || !(await readFile(output)).equals(image.value.data)) throw error;
}
console.log(output);
