import bpy
import os
import sys

# Get directory from command line
argv = sys.argv
argv = argv[argv.index("--") + 1:]  # Blender passes all args before "--"
input_dir = argv[0]
output_dir = argv[1]

# Ensure output directory exists
os.makedirs(output_dir, exist_ok=True)

# Remove all default objects
bpy.ops.object.select_all(action='SELECT')
bpy.ops.object.delete(use_global=False)

# Function to render a single GLTF file
def render_gltf(gltf_path, output_path):
    bpy.ops.import_scene.gltf(filepath=gltf_path)

    # Set render engine and transparency
    bpy.context.scene.render.engine = 'CYCLES'
    bpy.context.scene.cycles.device = 'CPU'
    bpy.context.scene.render.film_transparent = True
    bpy.context.scene.render.image_settings.file_format = 'PNG'
    bpy.context.scene.render.image_settings.color_mode = 'RGBA'
    bpy.context.scene.render.resolution_x = 480
    bpy.context.scene.render.resolution_y = 480
    bpy.context.scene.render.resolution_percentage = 100

    # Add camera if not present
    if 'Camera' not in bpy.data.objects:
        bpy.ops.object.camera_add(location=(4, -4, 4), rotation=(1.1, 0, 0.78))
        cam = bpy.context.active_object
        bpy.context.scene.camera = cam

    # Set up world environment for ambient light
    world = bpy.context.scene.world
    if world is None:
        world = bpy.data.worlds.new("World")
        bpy.context.scene.world = world
    world.use_nodes = True
    bg = world.node_tree.nodes.get('Background')
    if bg:
        bg.inputs['Color'].default_value = (1.0, 1.0, 1.0, 1.0)
        bg.inputs['Strength'].default_value = 0.7

    # Add a sun light for soft, natural shadows
    bpy.ops.object.light_add(type='SUN', align='WORLD', location=(0, 5, 5), rotation=(0.785, 0, -0.785))
    sun = bpy.context.active_object
    sun.data.energy = 2
    sun.data.angle = 0.1  # Radians. Larger angle gives softer shadows.

    # Center model
    for obj in bpy.context.scene.objects:
        if obj.type == 'MESH':
            obj.location = (0, 0, 0)

    # Render and save
    bpy.context.scene.render.filepath = output_path
    bpy.ops.render.render(write_still=True)

    # Cleanup
    bpy.ops.object.select_all(action='SELECT')
    bpy.ops.object.delete(use_global=False)

# Loop through all .gltf files
for filename in os.listdir(input_dir):
    if filename.lower().endswith(".gltf"):
        gltf_path = os.path.join(input_dir, filename)
        output_path = os.path.join(output_dir, os.path.splitext(filename)[0] + ".png")
        render_gltf(gltf_path, output_path)
