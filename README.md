<div align="center">

# ⚡ Free Fire OB56 Guest Account Generator REST API

[![Free Fire OB56](https://img.shields.io/badge/Free_Fire-OB56_Guest_Gen-FF6600?style=for-the-badge&logo=garena&logoColor=white)](https://github.com/memevaiya2O/guest-account-generator-ob56)
[![Python Version](https://img.shields.io/badge/Python-3.9%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://python.org)
[![Vercel Ready](https://img.shields.io/badge/Vercel-Deployed-000000?style=for-the-badge&logo=vercel&logoColor=white)](https://vercel.com)
[![License](https://img.shields.io/badge/License-MIT-4CAF50?style=for-the-badge)](LICENSE)

*Fast, automated, Vercel-ready REST API for real-time generation of 100% working Garena Free Fire OB56 Guest Accounts with default nickname prefix `xip`, full MajorLogin token grant, and active JWT session tokens.*

[Features](#-key-features) • [Primary Regions](#-primary-supported-regions) • [Endpoints](#-api-endpoints) • [Code Examples](#-integration-examples) • [JSON Schema](#-response-schema) • [Deployment](#-vercel-deployment) • [Developer](#-developer--support)

</div>

---

## 📌 Keywords & Metadata
`free-fire-guest-generator` `ff-ob56-account-generator` `garena-freefire-guest-api` `ff-guest-bot` `free-fire-account-creator` `ff-jwt-generator` `xip-prefix` `vercel-python-api` `riad-vai`

---

## ✨ Key Features

- ⚡ **Real-Time OB56 Account Creation**: Performs full Garena OAuth guest registration, MajorRegister, and MajorLogin on OB56 game servers.
- 🏷️ **Custom Prefix Support**: Account nicknames are automatically generated with prefix `xip` (e.g. `xip_AFQCN`).
- 🔑 **Complete Credential Payload**: Returns UID, Password, Account ID, Access Token, and JWT Token in one response.
- 🌍 **Multi-Region Support**: Full support for **Bangladesh (`BD`)**, **India (`IND`)**, **Pakistan (`PK`)**, **Singapore (`SG`)**, **Indonesia (`ID`)**, and **Thailand (`TH`)**.
- 🚀 **Vercel Serverless Ready**: Optimized for fast concurrent batch account creation and edge serverless deployment.

---

## 🌍 Primary Supported Regions

| Region Code | Country / Server | Free Fire Version | Status | Live Test Result |
| :--- | :--- | :--- | :--- | :--- |
| **`BD`** | Bangladesh | Free Fire OB56 | ✅ **Active & Verified** | 🟢 `UID: 8583047967` |
| **`IND`** | India | Free Fire MAX OB56 | ✅ **Active & Verified** | 🟢 `UID: 8583048120` |
| **`PK`** | Pakistan | Free Fire OB56 | ✅ **Active & Verified** | 🟢 `UID: 8583048237` |
| **`SG`** | Singapore | Free Fire OB56 | ✅ **Active & Verified** | 🟢 `UID: 8583048395` |
| **`ID`** | Indonesia | Free Fire OB56 | ✅ **Active & Verified** | 🟢 `UID: 8583048582` |
| **`TH`** | Thailand | Free Fire OB56 | ✅ **Active & Verified** | 🟢 `UID: 8583048768` |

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
| `region` | `BD` | String | Target Region (`BD`, `IND`, `PK`, `SG`, `ID`, `TH`) |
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

### cURL (Singapore)
```bash
curl -X GET "https://guest-account-generator-ob56.vercel.app/gen?count=1&region=SG&prefix=xip"
```

### cURL (Indonesia)
```bash
curl -X GET "https://guest-account-generator-ob56.vercel.app/gen?count=1&region=ID&prefix=xip"
```

### cURL (Thailand)
```bash
curl -X GET "https://guest-account-generator-ob56.vercel.app/gen?count=1&region=TH&prefix=xip"
```

---

## 📋 Response Schema

```json
{
  "status": "success",
  "developer": "riad vai",
  "count": 1,
  "region": "BD",
  "prefix": "xip",
  "accounts": [
    {
      "uid": "8583047967",
      "name": "xip_I8G62",
      "password": "E052E33B42D1B42035F4D0E3E65302F95E454573322AD932A39F07BCAC3D7DA7",
      "account_id": "19467134407",
      "access_token": "8eaec8a75ae4545f8d4bad227d15413cdd5a008b86e919ab82fca6f868621441",
      "jwt_token": "eyJhbGciOiJIUzI1NiIsInN2ciI6IjEiLCJ0eXAiOiJKV1QifQ...",
      "region": "BD",
      "date_created": "2026-12-18 04:36:00"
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

---

## 💖 Like API Endpoint

### `GET /like` or `POST /like`
Sends profile likes to any target Free Fire player UID using authenticated Level 14+ OB56 accounts.

#### Query Parameters:
| Parameter | Default | Type | Description |
| :--- | :--- | :--- | :--- |
| `target_uid` / `uid` | *Required* | String / Integer | Target Player UID (e.g. `3006053690`) |
| `count` | `1` | Integer | Number of likes to send (1 - 10) |
| `region` | `BD` | String | Target Region (`BD`, `IND`, `PK`, `SG`, `ID`, `TH`) |

#### cURL Example:
```bash
curl -X GET "https://guest-account-generator-ob56.vercel.app/like?target_uid=3006053690&count=5&region=BD"
```

#### JSON Response Schema:
```json
{
  "status": "success",
  "developer": "riad vai",
  "target_uid": "3006053690",
  "count": 5,
  "region": "BD",
  "sender_min_level": 14,
  "results": [
    {
      "sender_uid": "8583428050",
      "sender_name": "xip_B0EO0",
      "sender_level": 14,
      "status": "success"
    }
  ]
}
```
