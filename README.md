# creator-upload-pack

A small Python CLI that generates a **YouTube upload pack** from a video
topic — title ideas, a description template, tags, hashtags, and an
upload checklist — so small creators can copy-paste straight into
YouTube Studio instead of staring at a blank form.

Built by [Anurag Bhardwaj](https://github.com/anuragbhardwaj2869) while
running small YouTube channels and uploading every day.

## Quick start

No dependencies. Python 3.10+.

```bash
git clone https://github.com/anuragbhardwaj2869/creator-upload-pack.git
cd creator-upload-pack
python -m creator_upload_pack "counting 1 to 5 for kids" --channel "Kiddle Wink"
```

Or install it as a command:

```bash
pip install .
creator-upload-pack "animal sounds for kids" --channel "Kiddle Wink" \
  --audience "toddlers and preschoolers" -o upload-pack.md
```

## Example output

```markdown
# Upload pack: counting 1 to 5 for kids

## Title ideas
1. Counting 1 to 5 for kids | Kiddle Wink
2. Counting 1 to 5 for kids — Explained Simply | Kiddle Wink
...

## Description

Counting 1 to 5 for kids — everything you need to know, explained simply.
...

## Tags

counting, 1, 5, kids, counting 1 to 5 for kids, counting tutorial, ...

## Hashtags

#counting #1 #5 #youtube #creator

## Upload checklist

- [ ] Title chosen from the ideas above (under 60 characters if possible)
- [ ] Custom thumbnail uploaded (1280x720, big readable text)
- [ ] Audience set correctly (made for kids: yes/no)
...
```

## Options

| Flag | Meaning |
| --- | --- |
| `topic` | The video topic (required) |
| `--channel` | Channel name, appended to title ideas |
| `--audience` | Who the video is for, used in the description |
| `-o, --output` | Write the pack to a Markdown file instead of printing |

## Use as a library

```python
from creator_upload_pack import build_pack

pack = build_pack("learn colors", channel="Kiddle Wink")
print(pack.titles[0])
print(pack.to_markdown())
```

## Tests

```bash
pip install pytest
pytest
```

## License

MIT — see [LICENSE](LICENSE).
