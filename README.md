# 📘 QR Code Generator API

API completa em **Python + Flask** para geração de QR Codes altamente personalizáveis, incluindo versões **com logo** (obrigatória) e **sem logo**.  
Ideal para integração com sistemas, dashboards, geração dinâmica de QR para cartões digitais, sistemas de acesso, produtos e muito mais.

---

# 🚀 Funcionalidades

✅ Gerar QR Code com ou sem logo  
✅ Envio de logo via Base64  
✅ Personalização total:

- Cor do QR (`color`)
- Cor do fundo (`bg`)
- Tamanho da logo em % (`logo_size`)
- Formatos do fundo da logo: `circle`, `square`, `none`
- Cor do fundo da logo (`shape_color`)
- Padding/contorno (`shape_padding`)

✅ Resposta como imagem PNG  
✅ Rotas separadas para melhor organização  
✅ Simples de integrar em qualquer frontend, app mobile ou backend

---

# 🧱 Estrutura do Projeto

```
app.py               # Arquivo principal que inicia a API
qr_logo.py           # Rota /qrcode_json (QR com logo obrigatória)
qr.py                # Rota /qrcode_sem_logo (QR sem logo)
utils.py             # Funções utilitárias de geração de QR
requirements.txt     # Dependências
README.md            # Documentação
```

---

# 🛠️ Instalação

### 1️⃣ Instalar dependências

```bash
pip install -r requirements.txt
```

### 2️⃣ Executar o servidor

```bash
python app.py
```

### ✅ A API ficará disponível em:

```
http://127.0.0.1:5000
```

---

# 📡 Rotas da API

---

# 1️⃣ `/qrcode_json` — QR Code com logo (OBRIGATÓRIA)

**Método:** `POST`  
**Content-Type:** `application/json`  
**Descrição:** Gera QR Code com uma logo enviada em Base64.

---

## ✅ JSON completo

```json
{
  "url": "https://meusite.com",
  "logo_base64": "IMAGEM_EM_BASE64_AQUI",
  "color": "000000",
  "bg": "ffffff",
  "logo_size": 40,
  "shape": "circle",
  "shape_color": "ffffff",
  "shape_padding": 25
}
```

---

## 📝 Campos aceitos

| Campo         | Tipo   | Obrigatório | Padrão | Descrição             |
| ------------- | ------ | ----------- | ------ | --------------------- |
| url           | string | ✅ sim      | —      | Link codificado no QR |
| logo_base64   | string | ✅ sim      | —      | Logo em Base64        |
| color         | hex    | ❌ não      | 000000 | Cor do QR             |
| bg            | hex    | ❌ não      | ffffff | Fundo do QR           |
| logo_size     | número | ❌ não      | 40     | Tamanho da logo (%)   |
| shape         | string | ❌ não      | none   | none, circle, square  |
| shape_color   | hex    | ❌ não      | ffffff | Cor do fundo da logo  |
| shape_padding | número | ❌ não      | 25     | Contorno (em %)       |

---

# 🔥 Exemplo mínimo (funciona)

```json
{
  "url": "https://meusite.com",
  "logo_base64": "IMAGEM_EM_BASE64_AQUI"
}
```

---

# 2️⃣ `/qrcode_sem_logo` — QR Code sem logo

**Método:** `POST`  
**Content-Type:** `application/json`

---

## ✅ JSON completo

```json
{
  "url": "https://meusite.com",
  "color": "000000",
  "bg": "ffffff"
}
```

---

## ✅ JSON mínimo

```json
{
  "url": "https://meusite.com"
}
```

---

# 🖼️ Resposta

Ambas as rotas retornam:

✅ `Content-Type: image/png`  
✅ Arquivo da imagem do QR Code para download/exibição

---

# 🧪 Como testar (Postman, Insomnia)

### 1. Selecione:

```
POST → URL da rota
```

### 2. Escolha Body → Raw → JSON

### 3. Cole qualquer JSON acima

### 4. Envie

Você receberá a imagem PNG na resposta.

---

# 🔧 Troubleshooting

### ❌ “logo_base64 inválido”

Sua imagem não está corretamente codificada.  
Use:

```python
import base64

with open("logo.png", "rb") as f:
    print(base64.b64encode(f.read()).decode())
```

### ❌ QR saindo pequeno demais

Ajuste:

```json
"logo_size": 25
```

### ❌ Borda exagerada

Reduza:

```json
"shape_padding": 5
```

---

# 📦 Dependências

```
flask
qrcode
pillow
```

---

# 🏁 Licença

MIT — use como quiser.

---

Feito com ❤️ usando Python + Flask.
