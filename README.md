<div align="center">

# ⚡ Free Fire OB56 Guest Account Generator REST API

[![Free Fire OB56](https://img.shields.io/badge/Free_Fire-OB56_Guest_Gen-FF6600?style=for-the-badge&logo=garena&logoColor=white)](https://t.me/TribhujBhai)
[![Python Version](https://img.shields.io/badge/Python-3.9%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://python.org)
[![Vercel Ready](https://img.shields.io/badge/Vercel-Deployed-000000?style=for-the-badge&logo=vercel&logoColor=white)](https://vercel.com)
[![License](https://img.shields.io/badge/License-MIT-4CAF50?style=for-the-badge)](LICENSE)
[![Telegram Support](https://img.shields.io/badge/Telegram-@TribhujBhai-26A5E4?style=for-the-badge&logo=telegram&logoColor=white)](https://t.me/TribhujBhai)

*Fast, automated, Vercel-ready REST API for real-time generation of working Garena Free Fire OB56 Guest Accounts with default nickname prefix `xip`, full MajorLogin token grant, and active JWT session tokens.*

[Features](#-key-features) • [Endpoints](#-api-endpoints) • [Code Examples](#-integration-examples) • [JSON Schema](#-response-schema) • [Deployment](#-vercel-deployment) • [Developer](#-developer--support)

</div>

---

## 📌 Keywords & Metadata
`free-fire-guest-generator` `ff-ob56-account-generator` `garena-freefire-guest-api` `ff-guest-bot` `free-fire-account-creator` `ff-jwt-generator` `xip-prefix` `vercel-python-api` `riad-vai`

---

## ✨ Key Features

- ⚡ **Real-Time OB56 Account Creation**: Performs full Garena OAuth guest registration, MajorRegister, and MajorLogin on OB56 game servers.
- 🏷️ **Custom Prefix Support**: Account nicknames are automatically generated with prefix `xip` (e.g. `xip_ZL6WI`).
- 🔑 **Complete Credential Payload**: Returns UID, Password, Account ID, Access Token, and JWT Token in one response.
- 🌍 **Multi-Region Support**: Create accounts for Bangladesh (`BD`), India (`IND`), Middle East (`ME`), Singapore (`SG`), Indonesia (`ID`), and global regions.
- 🚀 **Vercel Serverless Ready**: Optimized for fast concurrent batch account creation and edge serverless deployment.

---

## 📁 Project Structure

```
guest-account-generator-ob56/
├── app.py              # Flask Web API Server & Endpoint Handlers
├── generator_core.py   # Protobuf Binary Engine, Garena OAuth & Guest Generator
├── requirements.txt    # Project Dependencies (Flask, CORS, Requests, PyCryptodome)
├── vercel.json         # Vercel Deployment Settings
├── LICENSE             # MIT License
└── README.md           # API Documentation
```

---

## ⚡ API Endpoints

### 1. Health Check
```http
GET /
```

---

### 2. Generate Guest Accounts Endpoint
```http
GET /gen?count={count}&region={region}&prefix=xip
```
*or via POST request:*
```http
POST /gen
Content-Type: application/json

{
  "count": 2,
  "region": "BD",
  "prefix": "xip"
}
```

#### Query Parameters:
| Parameter | Default | Type | Description |
| :--- | :--- | :--- | :--- |
| `count` | `1` | Integer | Number of accounts to generate (1 - 10) |
| `region` | `BD` | String | Target Garena Region (`BD`, `IND`, `ME`, `SG`, etc.) |
| `prefix` | `xip` | String | Account Name Prefix (e.g., `xip_ABC12`) |

---

## 💻 Integration Examples

### cURL
```bash
curl -X GET "https://guest-account-generator-ob56.vercel.app/gen?count=1&region=BD&prefix=xip"
```

### Python
```python
import requests

url = "https://guest-account-generator-ob56.vercel.app/gen"
params = {"count": 2, "region": "BD", "prefix": "xip"}
response = requests.get(url, params=params).json()

for acc in response["accounts"]:
    print(f"UID: {acc['uid']} | Name: {acc['name']} | JWT: {acc['jwt_token'][:30]}...")
```

### JavaScript / Node.js
```javascript
const axios = require('axios');

async function generateAccounts() {
  const res = await axios.get('https://guest-account-generator-ob56.vercel.app/gen?count=1&region=BD&prefix=xip');
  console.log(res.data);
}

generateAccounts();
```

---

## 📋 Response Schema

```json
{
  "status": "success",
  "developer": "riad vai",
  "telegram": "https://t.me/TribhujBhai",
  "count": 1,
  "region": "BD",
  "prefix": "xip",
  "accounts": [
    {
      "uid": "8583017850",
      "name": "xip_ZL6WI",
      "password": "E052E33B42D1B42035F4D0E3E65302F95E454573322AD932A39F07BCAC3D7DA7",
      "account_id": "19467047103",
      "access_token": "8eaec8a75ae4545f8d4bad227d15413cdd5a008b86e919ab82fca6f868621441",
      "jwt_token": "eyJhbGciOiJIUzI1NiIsInN2ciI6IjEiLCJ0eXAiOiJKV1QifQ...",
      "region": "BD",
      "date_created": "2026-12-18 04:27:52"
    }
  ]
}
```

---

## 🌐 Vercel Deployment

Deploy to Vercel in one click:

```bash
npm i -g vercel
vercel --prod
```

---

## 📄 License

This project is licensed under the [MIT License](LICENSE).

---

## 👨‍💻 Developer & Support

- **Developer**: [riad vai](https://t.me/TribhujBhai)
- **Telegram Channel**: [https://t.me/TribhujBhai](https://t.me/TribhujBhai)
- **Repository**: [guest-account-generator-ob56](https://github.com/memevaiya2O/guest-account-generator-ob56)
