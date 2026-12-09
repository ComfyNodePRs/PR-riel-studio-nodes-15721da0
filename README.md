# Riel Studio Nodes

Riel Studio saves a workflow as a ComfyUI workflow file. Its own nodes (Frame Sequence, Frame Sequence Output, Output Receiver, Track Points, Clip Source, BBox Encode) are written as ComfyUI nodes, with every wire and their Riel settings.

Without this pack, ComfyUI opens such a file and shows those nodes as missing nodes, wires included. With this pack, ComfyUI draws them with their names and rows, and keeps their Riel settings when it saves the file again.

## Install

```
comfy node install riel-studio-nodes
```

Or open the workflow in ComfyUI and install the missing pack from ComfyUI-Manager's window.

## What the nodes do in ComfyUI

They show the wiring. The nodes run inside Blender with Riel Studio, where they render the scene's frames and bring results back into it; queued in ComfyUI, they stop with a message saying so.

## License

AGPL-3.0-or-later, the same as the Riel Studio add-on.
