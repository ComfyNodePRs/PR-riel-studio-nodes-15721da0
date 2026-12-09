# SPDX-License-Identifier: AGPL-3.0-or-later
# Copyright (C) 2026 RielUniverse


class _AnyType(str):
    def __ne__(self, other):
        return False


class _AnyInputs(dict):
    def __init__(self, kind):
        self.kind = kind

    def __getitem__(self, key):
        return (self.kind,)

    def __contains__(self, key):
        return True


ANY = _AnyType("*")
PAIR = "RIEL_FRAME_PAIR"
RUNS_IN_RIEL = ("This is a Riel Studio node. It runs inside Blender with Riel Studio; "
                "in ComfyUI it shows the workflow's nodes and wires.")


class _RielNode:
    CATEGORY = "Riel Studio"
    FUNCTION = "run"
    DESCRIPTION = RUNS_IN_RIEL

    def run(self, **kwargs):
        raise RuntimeError(RUNS_IN_RIEL)


class RielFrameSequence(_RielNode):
    RETURN_TYPES = (PAIR,)
    RETURN_NAMES = ("to_output",)
    DESCRIPTION = "Frame Sequence: renders a camera's frames in Blender. " + RUNS_IN_RIEL

    @classmethod
    def INPUT_TYPES(cls):
        return {"required": {}}


class RielFrameSequenceOutput(_RielNode):
    RETURN_TYPES = ("IMAGE",)
    RETURN_NAMES = ("image",)
    DESCRIPTION = "Frame Sequence Output: the frames a Frame Sequence rendered. " + RUNS_IN_RIEL

    @classmethod
    def INPUT_TYPES(cls):
        return {"required": {"sequence_data": (PAIR,)}}


class RielOutputReceiver(_RielNode):
    RETURN_TYPES = ()
    DESCRIPTION = "Output Receiver: brings results back into the Blender scene. " + RUNS_IN_RIEL

    @classmethod
    def INPUT_TYPES(cls):
        return {"required": {}, "optional": _AnyInputs(ANY)}


class RielTrackPoints(_RielNode):
    RETURN_TYPES = ("STRING",)
    RETURN_NAMES = ("tracks",)
    DESCRIPTION = "Track Points: points tracked in the Blender scene. " + RUNS_IN_RIEL

    @classmethod
    def INPUT_TYPES(cls):
        return {"required": {}}


class RielClipSource(_RielNode):
    RETURN_TYPES = ("VIDEO",)
    RETURN_NAMES = ("VIDEO",)
    DESCRIPTION = "Clip Source: a clip of the Blender scene. " + RUNS_IN_RIEL

    @classmethod
    def INPUT_TYPES(cls):
        return {"required": {}}


class RielBBoxEncode(_RielNode):
    RETURN_TYPES = ("IMAGE",)
    RETURN_NAMES = ("preview",)
    DESCRIPTION = "BBox Encode: boxes laid out in the Blender scene. " + RUNS_IN_RIEL

    @classmethod
    def INPUT_TYPES(cls):
        return {"required": {}, "optional": {"background": ("IMAGE",)}}


NODE_CLASS_MAPPINGS = {
    "RielFrameSequence": RielFrameSequence,
    "RielFrameSequenceOutput": RielFrameSequenceOutput,
    "RielOutputReceiver": RielOutputReceiver,
    "RielTrackPoints": RielTrackPoints,
    "RielClipSource": RielClipSource,
    "RielBBoxEncode": RielBBoxEncode,
}

NODE_DISPLAY_NAME_MAPPINGS = {
    "RielFrameSequence": "Frame Sequence",
    "RielFrameSequenceOutput": "Frame Sequence Output",
    "RielOutputReceiver": "Output Receiver",
    "RielTrackPoints": "Track Points",
    "RielClipSource": "Clip Source",
    "RielBBoxEncode": "BBox Encode",
}

__all__ = ["NODE_CLASS_MAPPINGS", "NODE_DISPLAY_NAME_MAPPINGS"]
