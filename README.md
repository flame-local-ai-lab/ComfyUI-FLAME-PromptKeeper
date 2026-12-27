# FLAME PromptKeeper

A lightweight custom node for ComfyUI that saves dynamically generated prompts into PNG metadata and the embedded workflow, so you can restore, edit, and reuse them without running the LLM again.

**Generate. Save. Restore. Reuse.**

[English](#english) | [日本語](#日本語)

[Official project page](https://flamelocalailab.com/en/development/399bb4cc77684c879a69e701b3512eb9/) | [公式サイトで見る](https://flamelocalailab.com/development/399bb4cc77684c879a69e701b3512eb9/)

[Comfy Registry (English)](https://registry.comfy.org/nodes/flame-promptkeeper) | [Comfy Registry（日本語）](https://registry.comfy.org/ja/nodes/flame-promptkeeper)

## Screenshots / 使用例

**1. LLM-connected workflow / LLM接続時**

![LLM-connected workflow](usage.png)

**2. Restore and reuse without LLM / 復元・再利用時**

![Restored prompt](restore.png)

---
## English

### Why PromptKeeper?

When an LLM refines a prompt during workflow execution, the generated text is not necessarily preserved in the workflow's text widgets. Loading a generated PNG back into ComfyUI may restore the graph without restoring the actual refined prompt in an editable text field.

FLAME PromptKeeper solves this by saving the prompt it receives into its own text widget in the embedded workflow and into a separate PNG metadata field. No additional text node is required.

### Features

- Save runtime-generated prompts into PNG metadata and the embedded workflow.
- Restore the saved prompt by dragging the generated PNG back into ComfyUI.
- Disconnect the input to edit and reuse the restored prompt without executing the upstream LLM, provided it is not required elsewhere in the workflow.
- Force the node to execute for each queue run to prevent metadata from being skipped when upstream results are cached.
- No additional Python dependencies.

### Installation

Choose **one** of the three methods below. If you installed PromptKeeper using Git or a ZIP file, you don't need to reinstall it through ComfyUI Manager.

#### Option 1: ComfyUI Manager (Recommended)

1. Open ComfyUI Manager and search for `PromptKeeper` in the custom node list.
2. Look for **FLAME PromptKeeper** by **FLAME LOCAL AI LAB** with the orange flame icon.
3. Click **Install**. If prompted to choose a version, select the latest stable release.

#### Option 2: Git Clone

Open a terminal in `ComfyUI/custom_nodes/` and run:

```bash
git clone https://github.com/flame-local-ai-lab/ComfyUI-FLAME-PromptKeeper.git
```

#### Option 3: Download ZIP

1. On GitHub, select **Code → Download ZIP** and extract the archive.
2. Place the extracted repository folder in `ComfyUI/custom_nodes/`. Ensure that `__init__.py` is directly inside that folder.

#### After installation (all methods)

1. Restart ComfyUI.
2. Search for **FLAME PromptKeeper**, or find it under `FLAME/prompt`.

No additional Python dependencies are required.

### Usage

#### 1. Save a dynamically generated prompt

Connect the STRING output of your LLM or prompt-generation node to `prompt_in`. Connect PromptKeeper's `prompt` output to the text-encoding node used for image generation.

```text
LLM / Prompt Generator → FLAME PromptKeeper → CLIP Text Encode
```

Generate an image and save it as a PNG with workflow metadata enabled.

> [!NOTE]
> FLAME PromptKeeper is not a live preview node. Its text field is not automatically updated during image generation. The saved prompt appears when the workflow is restored from a generated PNG.
>
> To view the generated prompt during execution, use a separate preview node such as Preview Any.

#### 2. Restore the prompt

Drag the generated PNG onto the ComfyUI canvas to load its embedded workflow. The generated prompt will appear in PromptKeeper's `saved_prompt` text box.

#### 3. Edit and reuse

Disconnect the link to `prompt_in`. PromptKeeper will now use the contents of `saved_prompt`. Edit the text, change the seed, or adjust the image-generation settings and queue the workflow again.

There is no need to mute the LLM nodes if they are no longer required by any output in the workflow.

### Inputs and output

| Name | Type | Description |
| --- | --- | --- |
| `saved_prompt` | STRING | Editable text field; used when `prompt_in` is not connected. |
| `prompt_in` | STRING (optional) | Runtime-generated text; takes precedence even if it is empty. |
| `prompt` | STRING (output) | The active prompt passed to downstream nodes. |

### Metadata

PromptKeeper writes the active prompt to:

- The `refined_prompt` PNG metadata entry (a JSON-encoded string when saved by ComfyUI-compatible image savers).
- Its own `widgets_values[0]` in the embedded `workflow` JSON.

External tools can read `refined_prompt` without needing to search the workflow graph.

### Limitations and notes

- Use one PromptKeeper per workflow for the main prompt. With multiple instances, the top-level `refined_prompt` entry can be overwritten by another instance.
- Subgraphs are not supported in this release.
- Connect the node inline with the image-generation path to ensure it runs before the image-saving node.
- The PNG saver must preserve workflow and extra metadata. Metadata-stripping tools and some image-sharing services may remove it.
- PromptKeeper intentionally invalidates its own execution cache. Downstream nodes may execute again even when their inputs would otherwise be unchanged.
- Restoring a prompt does not guarantee pixel-identical images; model files, settings, and the runtime environment also matter.
- Saved metadata may contain prompts and workflow details. Review metadata before sharing images publicly.

### Tested environment

- OS: Windows 11 Home 64-bit (build `26300.9974`)
- ComfyUI: `v0.46.0-47-g62879ac7f` (commit `62879ac7f`)
- Python: `3.13.17`
- Tested on: 2026-12-07
- NVIDIA GeForce RTX 4070 Ti SUPER (16 GB)
- D2 Save Image Eagle: PNG metadata preservation and workflow restoration
- Consecutive image generation with cached upstream LLM results
- Restoring the prompt and generating again after disconnecting `prompt_in`

These are the author's tested conditions, not a guarantee of compatibility with every ComfyUI version or image-saving node.

---

## 日本語

FLAME PromptKeeperは、LLMなどが実行時に生成したプロンプトをPNGメタデータとワークフロー内に保存し、後から復元・編集・再利用できるComfyUI用カスタムノードです。

### 開発の背景

LLMでプロンプトをリファインした場合、生成時のテキストがワークフローのテキスト欄に保存されるとは限りません。生成画像をComfyUIにドラッグ＆ドロップしても、実際に使用したプロンプトを編集可能な状態で取り出せないことがあります。

FLAME PromptKeeperは、生成されたプロンプトを自身のテキスト欄とPNGメタデータへ保存することで、この問題を解決します。別途保存用のテキストノードを配置する必要はありません。

### 主な機能

- 実行時に生成されたプロンプトをPNGメタデータとワークフローに保存。
- 生成PNGをComfyUIにドラッグ＆ドロップするだけでプロンプトを復元。
- 入力の接続を解除するだけで、復元プロンプトの編集・通常のT2I生成が可能。
- 上流のLLMがキャッシュによってスキップされる場合にも、保存処理を毎回実行。
- 追加のPythonライブラリは不要。

### インストール

以下の方法から **1つだけ** 選んでください。すでにGit CloneやZIPで導入している場合は、ComfyUI Managerから再インストールする必要はありません。

#### 方法1：ComfyUI Manager（推奨）

1. ComfyUIのカスタムノードマネージャーを開き、「すべての拡張機能」で `PromptKeeper` と検索します。
2. 作者名が **FLAME LOCAL AI LAB** の **FLAME PromptKeeper** を探します。オレンジ色の炎のアイコンが目印です。
3. **「インストール」** をクリックします。バージョンの選択を求められたら、最新の安定版を選んでください。

#### 方法2：Git Clone

`ComfyUI/custom_nodes/` ディレクトリでターミナルを開き、以下のコマンドを実行してください。

```bash
git clone https://github.com/flame-local-ai-lab/ComfyUI-FLAME-PromptKeeper.git
```

#### 方法3：ZIPダウンロード

1. GitHubの **Code → Download ZIP** からダウンロードし、解凍します。
2. 解凍したフォルダを `ComfyUI/custom_nodes/` に配置します。フォルダの直下に `__init__.py` があることを確認してください。

#### インストール後の手順（共通）

1. ComfyUIを再起動します。
2. ノード検索で **FLAME PromptKeeper** と入力するか、`FLAME/prompt` カテゴリから追加します。

追加のPythonライブラリのインストールは不要です。

### 使い方

#### 1. 動的プロンプトを保存する

LLMなどのSTRING出力を `prompt_in` に接続し、`prompt` 出力を画像生成に使用するテキストエンコードノードへ接続します。

```text
LLM / プロンプト生成 → FLAME PromptKeeper → CLIP Text Encode
```

ワークフローのメタデータを有効にした状態で、画像をPNG形式で保存します。

> [!NOTE]
> FLAME PromptKeeperはリアルタイムのプレビューノードではありません。画像生成時にテキスト欄が自動更新されることはなく、生成PNGからワークフローを復元した際に保存されたプロンプトが表示されます。
>
> 生成時にプロンプトを確認したい場合は、Preview Anyなどのプレビューノードを併用してください。

#### 2. プロンプトを復元する

生成したPNGをComfyUIのキャンバスへドラッグ＆ドロップします。ワークフローが復元され、FLAME PromptKeeperの `saved_prompt` 欄に生成時のプロンプトが表示されます。

#### 3. 編集して再利用する

`prompt_in` の接続を解除すると、`saved_prompt` の内容が使用されます。そのまま通常のT2Iとして画像を生成したり、プロンプトを編集して派生作品を制作したりできます。

LLM関連ノードが他の出力からも必要とされていなければ、それらをミュートする必要もありません。

### 入出力

| 名前 | 型 | 説明 |
| --- | --- | --- |
| `saved_prompt` | STRING | 編集可能なテキスト欄。`prompt_in` が未接続の場合に使用。 |
| `prompt_in` | STRING（任意） | 実行時のプロンプト入力。空文字でも接続側の値を優先。 |
| `prompt` | STRING（出力） | 後続ノードへ渡すプロンプト。 |

### メタデータ仕様

使用するプロンプトは以下の2か所に保存されます。

- PNGメタデータの `refined_prompt`（対応する保存ノードではJSON形式の文字列）
- `workflow` JSON内にある自ノードの `widgets_values[0]`

外部ツールからは `refined_prompt` を直接読み取ることができます。

### 制限事項・注意点

- 1ワークフローにつき1つの使用を推奨します。複数配置すると `refined_prompt` が上書きされる場合があります。
- 本バージョンはサブグラフ非対応です。
- 画像保存前に実行されるよう、画像生成経路に中継接続してください。
- ワークフローや追加メタデータを保持するPNG保存ノードが必要です。画像編集・共有サービスによってメタデータが削除される場合があります。
- 保存漏れを防ぐため、本ノードは毎回実行されます。下流ノードも再実行される場合があります。
- プロンプトの復元は画像の完全一致を保証するものではありません。
- PNGにはプロンプトやワークフローの情報が含まれます。公開・共有前にご確認ください。

### 動作確認環境

- OS：Windows 11 Home 64-bit（ビルド `26300.9974`）
- ComfyUI：`v0.46.0-47-g62879ac7f`（コミット `62879ac7f`）
- Python：`3.13.17`
- 動作確認日：2026年12月7日
- NVIDIA GeForce RTX 4070 Ti SUPER（16GB）
- D2 Save Image EagleでのPNGメタデータ保存・ワークフロー復元
- 上流LLMのキャッシュ利用時の連続生成
- 復元後の入力切断・再生成

すべてのComfyUIバージョンおよび画像保存ノードでの動作を保証するものではありません。

---

## License

MIT License

## Author

[FLAME LOCAL AI LAB](https://flamelocalailab.com/en/)

[note — FLAME LOCAL AI LAB](https://note.com/open_rue2443)
