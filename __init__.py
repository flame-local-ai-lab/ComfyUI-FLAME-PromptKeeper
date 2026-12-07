import uuid


class FLAMEPromptKeeper:
    @classmethod
    def INPUT_TYPES(cls):
        return {
            "required": {
                "saved_prompt": ("STRING", {
                    "multiline": True,
                    "default": "",
                    "placeholder": "Saved prompt will appear here when restored from a generated PNG."
                }),
            },
            "optional": {
                "prompt_in": ("STRING", {"forceInput": True}),
            },
            "hidden": {
                "extra_pnginfo": "EXTRA_PNGINFO",
                "unique_id": "UNIQUE_ID",
            },
        }

    RETURN_TYPES = ("STRING",)
    RETURN_NAMES = ("prompt",)
    FUNCTION = "keep"
    CATEGORY = "FLAME/prompt"
    OUTPUT_NODE = True

    @classmethod
    def IS_CHANGED(cls, **kwargs):
        # シードや解像度のみ変更して再生成した際にキャッシュで書き込みがスキップされるのを防ぐ
        return uuid.uuid4().hex

    def keep(self, saved_prompt="", prompt_in=None, extra_pnginfo=None, unique_id=None):
        # 上流が接続されていればその値を使用（空文字でも過去プロンプトへ勝手にフォールバックしない）
        active_prompt = prompt_in if prompt_in is not None else saved_prompt

        if isinstance(extra_pnginfo, dict):
            # 外部ツールからも直接読めるようにPNGメタデータのトップレベルにも記録
            extra_pnginfo["refined_prompt"] = active_prompt

            # ワークフローJSON内の自分自身（unique_id）を探してwidgets_valuesを上書き
            workflow = extra_pnginfo.get("workflow")
            if isinstance(workflow, dict):
                target_id = str(unique_id)
                for node in workflow.get("nodes", []):
                    if str(node.get("id")) == target_id:
                        node["widgets_values"] = [active_prompt]
                        break

        return (active_prompt,)


NODE_CLASS_MAPPINGS = {
    "FLAMEPromptKeeper": FLAMEPromptKeeper,
}

NODE_DISPLAY_NAME_MAPPINGS = {
    "FLAMEPromptKeeper": "FLAME PromptKeeper",
}