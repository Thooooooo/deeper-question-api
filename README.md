# DEEPER Question API — Free Bilingual Deep Questions API (No Auth, CORS Enabled)

**Free public JSON API with 250 deep conversation questions in English and Vietnamese.**
No API key. No sign-up. CORS enabled for every origin. Like [catfact.ninja](https://catfact.ninja), but for questions worth getting lost in.

- **Base URL:** `https://game.dientuductho.com`
- **Live docs + "Try it":** https://game.dientuductho.com/api
- **OpenAPI 3.1:** https://game.dientuductho.com/api/openapi.json (also in this repo: [`openapi.json`](openapi.json))
- **For LLMs:** https://game.dientuductho.com/llms.txt · full text: https://game.dientuductho.com/llms-full.txt
- **The game the questions come from:** https://game.dientuductho.com/

| Auth | HTTPS | CORS | Format | Rate limit |
|---|---|---|---|---|
| No | Yes | Yes (`*`) | JSON, UTF-8 | 60 requests / minute / IP |

Use it for icebreakers, journaling prompts, couple/friend/family conversation apps, Discord or Telegram bots, English ↔ Vietnamese language-learning apps, or just to practise `fetch()` against a real API.

## Quick start

```bash
curl "https://game.dientuductho.com/api/question"
```

```json
{
  "id": 42,
  "level": 1,
  "level_name": "Warm Up",
  "category": "friendship",
  "question": "What's the longest friendship you still hold onto today?",
  "vi": "Tình bạn lâu năm nhất mà bạn vẫn còn giữ được cho đến hôm nay là bao lâu?",
  "length": 56
}
```

## Endpoints

| Method | Path | Returns |
|---|---|---|
| GET | `/api/question` | One random question |
| GET | `/api/questions` | Paginated list (`page`, `limit` 1-50, default 10) |
| GET | `/api/questions/{id}` | One question by id (1-250) |
| GET | `/api/levels` | The 5 depth levels with counts |
| GET | `/api/categories` | The 10 categories with counts |
| GET | `/api` | Docs (HTML, or Markdown with `Accept: text/markdown`) |
| GET | `/api/openapi.json` | OpenAPI 3.1 spec |

## Filters

Work on `/api/question` and `/api/questions`:

| Parameter | Values | Meaning |
|---|---|---|
| `level` | `1`-`5`, comma separated | 1 Warm Up · 2 Personal · 3 Honest · 4 Deep · 5 Very Deep |
| `category` | `self`, `friendship`, `love`, `family`, `future`, `past`, `dreams`, `fear`, `life`, `growth` | One or more, comma separated, case-insensitive |
| `lang` | `en`, `vi` | Omit for both texts; with `lang`, `question` holds only that language |
| `max_length` | integer ≥ 1 | Only questions whose `question` is at most this many characters |

Example: `https://game.dientuductho.com/api/question?level=4,5&category=life&lang=vi`

```json
{"id":157,"level":4,"level_name":"Deep","category":"life","lang":"vi","question":"Khoảnh khắc cô đơn cùng cực nhất bạn từng nếm trải trong đời là khi nào?","length":72}
```

`length` is always the number of characters in `question`.

### Paginated list

`GET /api/questions?page=2&limit=3`

```json
{
  "current_page": 2, "per_page": 3, "total": 250, "last_page": 84, "from": 4, "to": 6,
  "next_page_url": "https://game.dientuductho.com/api/questions?limit=3&page=3",
  "prev_page_url": "https://game.dientuductho.com/api/questions?limit=3&page=1",
  "data": [ { "id": 4, "...": "..." } ]
}
```

## Errors

JSON `{"error": "..."}` with a message that lists the allowed values.

| Status | When |
|---|---|
| 400 | Invalid parameter |
| 404 | Nothing matches the filters, unknown id or path |
| 405 | Method other than GET / HEAD / OPTIONS |
| 429 | Over 60 requests in 60 seconds from your IP — wait `Retry-After` seconds |

Every response has `Access-Control-Allow-Origin: *`, `X-RateLimit-Limit` and `X-RateLimit-Remaining`.

## Code examples

See [`examples/`](examples/) for runnable files.

**JavaScript (browser or Node 18+)**

```js
const res = await fetch("https://game.dientuductho.com/api/question?category=love");
const { question, vi } = await res.json();
console.log(question, "/", vi);
```

**Python**

```python
import requests

q = requests.get(
    "https://game.dientuductho.com/api/question",
    params={"level": "3,4", "lang": "vi"},
    timeout=10,
).json()
print(q["question"])
```

**All 250 questions in 5 calls**

```bash
for p in 1 2 3 4 5; do curl -s "https://game.dientuductho.com/api/questions?limit=50&page=$p"; echo; done
```

## Tiếng Việt

API công khai, **miễn phí, không cần API key**, bật CORS cho mọi trang web. Trả về 250 câu hỏi trò chuyện sâu của trò chơi [DEEPER](https://game.dientuductho.com/), mỗi câu có cả tiếng Anh (`question`) và tiếng Việt (`vi`).

- Câu ngẫu nhiên: `GET https://game.dientuductho.com/api/question`
- Chỉ lấy tiếng Việt: thêm `?lang=vi`
- Lọc theo độ sâu: `level=1..5` (Làm quen → Rất sâu), theo chủ đề: `category=love,family,…`
- Danh sách phân trang: `GET /api/questions?page=1&limit=50`
- Giới hạn 60 lần gọi mỗi phút cho mỗi IP

Hợp để làm bot Discord/Telegram, app trò chuyện cho cặp đôi/bạn bè/gia đình, app học tiếng Anh, hoặc luyện gọi API khi học lập trình.

## Notes

- The API runs on a small home server and sleeps when idle, so the first request after a quiet period can take about a second.
- Please cache `/api/questions` if you need the whole set, and stay under 60 requests per minute.
