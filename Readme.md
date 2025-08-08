# Model to PNG Renderer

This project converts 3D models in GLTF format to PNG images using Blender.

## Overview
The script `render_gltf.py` automates the process of importing GLTF models, setting up the scene in Blender, rendering the model, and saving the rendered PNG image.

## Prerequisites
- [Blender](https://www.blender.org/) installed on your machine.
- Python (bundled with Blender) with access to required modules.

## Project Structure
```
model-to-png/
├── Readme.md         # This file
├── render_gltf.py      # Python script to render GLTF models
├── models/            # Folder containing .gltf files (3D models)
└── screenshots/       # Output folder where rendered images are saved
```

## Usage
1. Open your terminal and navigate to the project directory:
   ```sh
   cd /Users/username/Desktop/code/model-to-png
   ```
2. Run the rendering script using Blender in background mode:
   ```sh
   blender --background --python render_gltf.py -- models screenshots
   ```
   - The `--background` flag allows Blender to run without a graphical interface.
   - The script processes all `.gltf` files in the `models` folder and saves the resulting `.png` images in the `screenshots` folder.

## Customization
- Modify render settings (resolution, engine, lighting, etc.) inside `render_gltf.py` as needed.
- Adjust camera and lighting configurations based on your requirements.

## Troubleshooting
- Ensure that the paths for input (`models`) and output (`screenshots`) directories exist.
- Verify that you are using a compatible version of Blender that supports the Cycles render engine.
- For more verbose output, consider running Blender with additional flags (e.g., `--verbose`).

## License
Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with the License. You may obtain a copy of the License at

[http://www.apache.org/licenses/LICENSE-2.0](http://www.apache.org/licenses/LICENSE-2.0)

Unless required by applicable law or agreed to in writing, software distributed under the License is distributed on an "AS IS" BASIS, WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied. See the License for the specific language governing permissions and limitations under the License.

## Acknowledgements
- Blender Foundation for making Blender available as a versatile 3D tool.
- This project is inspired by the need for a simple command-line tool to render 3D models to images.