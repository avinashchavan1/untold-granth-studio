#!/bin/bash
# Runs ON a Colab machine, in /content (colabfarm.py sends it as setup.sh): the kit and the code are unpacked, Blender's Python goes into /content/v. Saved in git Jan 1 2027 (it lived only on the owner's Mac before).
# Colab's own Python is not the 3.13 that bpy 5.3.1 needs, so uv brings one.       Made on this side by colab_pack.sh
set -e; cd /content; mkdir -p b3 repo; tar xf kit.tar -C b3; rm -f kit.tar; tar xf code.tar -C repo
pip install -q uv; [ -x v/bin/python ] || uv venv -q --python 3.13 v
uv pip install -q --python v/bin/python bpy==5.3.1 numpy scipy opencv-python-headless pillow requests onnxruntime huggingface_hub
dpkg -s libxkbcommon0 libsm6 libxi6 libxxf86vm1 libxfixes3 libgl1 libegl1 >/dev/null 2>&1 || { apt-get -qq update && apt-get -qq install -y libxkbcommon0 libsm6 libxi6 libxxf86vm1 libxfixes3 libgl1 libegl1; } >/dev/null
export B3D_HOME=/content/b3; PYTHONPATH=repo/studio/engine/b3d v/bin/python -c "import base, bpy, cv2, scipy; p = bpy.context.preferences.addons['cycles'].preferences; p.get_devices(); print('blender', bpy.app.version_string, 'people add-on ok, cards:', [d.name for d in p.devices if d.type != 'CPU'])"
echo SETUP DONE
