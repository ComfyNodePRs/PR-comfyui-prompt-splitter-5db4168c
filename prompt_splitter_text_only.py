# =========================================================
# Base helper (no node)
# =========================================================

def split_text_lines(text, max_lines):
    lines = [l.strip() for l in text.splitlines() if l.strip()]
    while len(lines) < max_lines:
        lines.append("")
    return lines[:max_lines]


# =========================================================
# Prompt Splitter - 3 Lines
# =========================================================

class PromptSplitter3Lines:
    @classmethod
    def INPUT_TYPES(cls):
        return {
            "required": {
                "text": (
                    "STRING",
                    {
                        "multiline": True,
                        "default": ""
                    }
                )
            }
        }

    RETURN_TYPES = ("STRING", "STRING", "STRING")
    RETURN_NAMES = ("line_1", "line_2", "line_3")
    FUNCTION = "split"
    CATEGORY = "Text"

    def split(self, text):
        lines = split_text_lines(text, 3)
        return tuple(lines)


# =========================================================
# Prompt Splitter - 5 Lines
# =========================================================

class PromptSplitter5Lines:
    @classmethod
    def INPUT_TYPES(cls):
        return {
            "required": {
                "text": (
                    "STRING",
                    {
                        "multiline": True,
                        "default": ""
                    }
                )
            }
        }

    RETURN_TYPES = ("STRING", "STRING", "STRING", "STRING", "STRING")
    RETURN_NAMES = ("line_1", "line_2", "line_3", "line_4", "line_5")
    FUNCTION = "split"
    CATEGORY = "Text"

    def split(self, text):
        lines = split_text_lines(text, 5)
        return tuple(lines)


# =========================================================
# Prompt Splitter - 10 Lines
# =========================================================

class PromptSplitter10Lines:
    @classmethod
    def INPUT_TYPES(cls):
        return {
            "required": {
                "text": (
                    "STRING",
                    {
                        "multiline": True,
                        "default": ""
                    }
                )
            }
        }

    RETURN_TYPES = (
        "STRING", "STRING", "STRING", "STRING", "STRING",
        "STRING", "STRING", "STRING", "STRING", "STRING",
    )

    RETURN_NAMES = (
        "line_1", "line_2", "line_3", "line_4", "line_5",
        "line_6", "line_7", "line_8", "line_9", "line_10",
    )

    FUNCTION = "split"
    CATEGORY = "Text"

    def split(self, text):
        lines = split_text_lines(text, 10)
        return tuple(lines)


# =========================================================
# Node registration
# =========================================================

NODE_CLASS_MAPPINGS = {
    "PromptSplitter3Lines": PromptSplitter3Lines,
    "PromptSplitter5Lines": PromptSplitter5Lines,
    "PromptSplitter10Lines": PromptSplitter10Lines,
}

NODE_DISPLAY_NAME_MAPPINGS = {
    "PromptSplitter3Lines": "Prompt Splitter (3 Lines)",
    "PromptSplitter5Lines": "Prompt Splitter (5 Lines)",
    "PromptSplitter10Lines": "Prompt Splitter (10 Lines)",
}
