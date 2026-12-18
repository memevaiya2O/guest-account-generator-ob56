<div align="center">

# ⚡ Free Fire OB56 Guest Account Generator REST API

[![Free Fire OB56](https://img.shields.io/badge/Free_Fire-OB56_Guest_Gen-FF6600?style=for-the-badge&logo=garena&logoColor=white)](https://github.com/memevaiya2O/guest-account-generator-ob56)
[![Python Version](https://img.shields.io/badge/Python-3.9%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://python.org)
[![Vercel Ready](https://img.shields.io/badge/Vercel-Deployed-000000?style=for-the-badge&logo=vercel&logoColor=white)](https://vercel.com)
[![License](https://img.shields.io/badge/License-MIT-4CAF50?style=for-the-badge)](LICENSE)

*Fast, automated, Vercel-ready REST API for real-time generation of 100% working Garena Free Fire OB56 Guest Accounts with default nickname prefix `xip`, full MajorLogin token grant, and active JWT session tokens.*

[Features](#-key-features) • [Supported Regions](#-supported-regions) • [Endpoints](#-api-endpoints) • [Code Examples](#-integration-examples) • [JSON Schema](#-response-schema) • [Deployment](#-vercel-deployment) • [Developer](#-developer--support)

</div>

---

## 📌 Keywords & Metadata
`free-fire-guest-generator` `ff-ob56-account-generator` `garena-freefire-guest-api` `ff-guest-bot` `free-fire-account-creator` `ff-jwt-generator` `xip-prefix` `vercel-python-api` `riad-vai`

---

## ✨ Key Features

- ⚡ **Real-Time OB56 Account Creation**: Performs full Garena OAuth guest registration, MajorRegister, and MajorLogin on OB56 game servers.
- 🏷️ **Custom Prefix Support**: Account nicknames are automatically generated with prefix `xip` (e.g. `xip_AFQCN`).
- 🔑 **Complete Credential Payload**: Returns UID, Password, Account ID, Access Token, and JWT Token in one response.
- 🌍 **Multi-Region Support**: Dedicated IP pools, area configurations, and language packs for **Bangladesh (`BD`)**, **India (`IND`)**, **Pakistan (`PK`)**, **Middle East (`ME`)**, **Singapore (`SG`)**, **Indonesia (`ID`)**, **Thailand (`TH`)**, **Vietnam (`VN`)**, **Brazil (`BR`)**, **South America (`SAC`)**, **Europe (`EU`)**, and **North America (`US`)**.
- 🚀 **Vercel Serverless Ready**: Optimized for fast concurrent batch account creation and edge serverless deployment.

---

## 🌍 Supported Regions

| Region Code | Country / Server | Free Fire Version | Status |
| :--- | :--- | :--- | :--- |
| **`BD`** | Bangladesh | Free Fire OB56 | ✅ Active & Supported |
| **`IND`** | India | Free Fire MAX OB56 | ✅ Active & Supported |
| **`PK`** | Pakistan | Free Fire OB56 | ✅ Active & Supported |
| **`ME`** | Middle East | Free Fire OB56 | ✅ Active & Supported |
| **`SG`** | Singapore | Free Fire OB56 | ✅ Active & Supported |
| **`ID`** | Indonesia | Free Fire OB56 | ✅ Active & Supported |
| **`TH`** | Thailand | Free Fire OB56 | ✅ Active & Supported |
| **`VN`** | Vietnam | Free Fire OB56 | ✅ Active & Supported |
| **`BR`** | Brazil | Free Fire OB56 | ✅ Active & Supported |
| **`SAC`** | South America | Free Fire OB56 | ✅ Active & Supported |
| **`CIS`** | Russia & CIS | Free Fire OB56 | ✅ Active & Supported |
| **`EU`** | Europe | Free Fire OB56 | ✅ Active & Supported |

---

## 📁 Project Structure

```
guest-account-generator-ob56/
├── app.py              # Flask Web API Server & Endpoint Handlers
├── generator_core.py   # Protobuf Binary Engine, Garena OAuth & Guest Generator
├── requirements.txt    # Project Dependencies (Flask, CORS, Requests, PyCryptodome)
├── vercel.json         # Vercel Deployment Settings
├── .vercelignore       # Vercel Deployment Ignore Filter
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
| `region` | `BD` | String | Target Region (`BD`, `IND`, `PK`, `ME`, `SG`, etc.) |
| `prefix` | `xip` | String | Account Name Prefix (e.g., `xip_ABC12`) |

---

## 💻 Integration Examples

### cURL (Bangladesh)
```bash
curl -X GET "https://guest-account-generator-ob56.vercel.app/gen?count=1&region=BD&prefix=xip"
```

### cURL (India)
```bash
curl -X GET "https://guest-account-generator-ob56.vercel.app/gen?count=1&region=IND&prefix=xip"
```

### cURL (Pakistan)
```bash
curl -X GET "https://guest-account-generator-ob56.vercel.app/gen?count=1&region=PK&prefix=xip"
```

### Python
```python
import requests

url = "https://guest-account-generator-ob56.vercel.app/gen"
params = {"count": 1, "region": "PK", "prefix": "xip"}
response = requests.get(url, params=params).json()

for acc in response["accounts"]:
    print(f"UID: {acc['uid']} | Name: {acc['name']} | Region: {acc['region']} | JWT: {acc['jwt_token'][:30]}...")
```

---

## 📋 Response Schema

```json
{
  "status": "success",
  "developer": "riad vai",
  "count": 1,
  "region": "PK",
  "prefix": "xip",
  "accounts": [
    {
      "uid": "8583043473",
      "name": "xip_I7WVU",
      "password": "E052E33B42D1B42035F4D0E3E65302F95E454573322AD932A39F07BCAC3D7DA7",
      "account_id": "19467121451",
      "access_token": "8eaec8a75ae4545f8d4bad227d15413cdd5a008b86e919ab82fca6f868621441",
      "jwt_token": "eyJhbGciOiJIUzI1NiIsInN2ciI6IjEiLCJ0eXAiOiJKV1QifQ...",
      "region": "PK",
      "date_created": "2026-12-18 04:35:12"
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
- **Repository**: [guest-account-generator-ob56](https://github.com/memevaiya2O/guest-account-generator-ob56)
