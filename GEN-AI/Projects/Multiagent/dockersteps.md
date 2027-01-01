BE = 
Oh, then **you don't need to create&#x20;**`pyproject.toml`**&#x20;or&#x20;**`uv.lock`**&#x20;right now.** We can use your existing `requirements.txt` for Docker.

## **1. Your Backend structure**

```
backened/
├── app/
│   ├── core/
│   ├── tools/
│   ├── agents/
│   ├── workflows/
│   ├── api/
│   ├── schemas/
│   └── main.py
├── requirements.txt
├── .env
├── Dockerfile
└── .dockerignore
```

## **2. Create Backend Dockerfile**

Location: `backened/Dockerfile`

```

FROM python:3.14-slim

WORKDIR /app

COPY requirements.txt .

RUN pip install --no-cache-dir -r requirements.txt

COPY app ./app

EXPOSE 8000

CMD ["sh", "-c", "uvicorn app.main:app --host 0.0.0.0 --port ${PORT:-8000}"]

```

### **Hindi explanation**

| Code                      | Purpose                                    |
| ------------------------- | ------------------------------------------ |
| `FROM python:3.14-slim`   | Python environment create karta hai        |
| `WORKDIR /app`            | Container ka working folder set karta hai  |
| `COPY requirements.txt .` | Requirements file copy karta hai           |
| `RUN pip install ...`     | Required Python packages install karta hai |
| `COPY app ./app`          | Backend source code copy karta hai         |
| `EXPOSE 8000`             | Backend port declare karta hai             |
| `CMD`                     | FastAPI server start karta hai             |

## **3. Create .dockerignore**

Location: `backened/.dockerignore`

```
.venv/
__pycache__/
*.pyc
.env
.git/
```

**Purpose:** Local virtual environment, cache, secrets aur Git files ko Docker build context se exclude karna.

## **4. Build Backend Docker Image**

Project root folder mein jao:

```
cd D:\React\GENAI_projects\01.multi-agent-ai-research-system
```

Then run:

```
docker build -t research-backend ./backened
```

## **5. Run Backend Container**

```
docker run --env-file ./backened/.env -p 8000:8000 research-backend
```

Browser mein open karo:

[http://localhost:8000/docs](http://localhost:8000/docs?utm_source=chatgpt.com)

Agar Swagger API docs open hote hain, toh tumhara backend Docker container successfully run ho raha hai. 🎉

**Next:** Backend Docker successfully run hone ke baad hum React frontend ka Dockerfile aur `docker-compose.yml` banayenge, jisse dono ek command se run honge.

FE = 
Great! Ab hum tumhare **Multi-Agent AI Research System ko Docker ke through run karna seekhenge**, beginner level se.

Tumne Docker Desktop install kar liya hai. Abhi hum deployment par jump nahi karenge. Pehle local machine par Docker se frontend aur backend successfully run karenge, phir cloud par deploy karenge.

Main tumhe har step mein bataunga:

- Kaunsi file create karni hai.
- Kis folder mein create karni hai.
- Complete code kya hoga.
- Code ka purpose Hindi mein kya hai.
- Kaunsi command run karni hai.
- Expected output kya hoga.

## **1. Hum kya banayenge?**

## **Multi-Agent AI Research System**

Dockerized full-stack application

**React Frontend**

User enters research topic

Nginx serves production UI

**FastAPI Backend**

Search → Reader → Writer → Critic

Groq + Tavily APIs

**Docker Compose**

Runs and manages both containers together

## **2. Our existing project folder**

Hum tumhara existing project use karenge. Naya project banane ki zaroorat nahi hai.

```
01.multi-agent-ai-research-system/
│
├── frontend/
│   ├── src/
│   ├── public/
│   ├── package.json
│   ├── package-lock.json
│   └── .env
│
├── backened/
│   ├── app/
│   │   ├── core/
│   │   ├── tools/
│   │   ├── agents/
│   │   ├── workflows/
│   │   ├── api/
│   │   ├── schemas/
│   │   └── main.py
│   ├── pyproject.toml
│   ├── uv.lock
│   └── .env
│
└── README.md
```

Hum ismein Docker ki files add karenge.

## **3. First check Docker is running**

Open Docker Desktop.

[Pico C/C++ Development with Visual Studio Code (VS Code): A Development Container Approach! - element14 Community](https://images.openai.com/static-rsc-4/kdrYl6ZnLedXnTM9ZWOVuMjcVSMdnSzeaC57f0FJxc7sDzC8Fxx7iVMMw0k9IHPsOeG3ZRExzW2UMpPC_lJ3LTjIBcHBxELClLpdIfTD2RCi8hbv8E8VF3TOUoxkUNgI4NgoahjsZx_hKmMwTXipPHU8XrykYZD638UkN2mgur8?purpose=inline)

[community.element14.com](https://community.element14.com/products/raspberry-pi/b/blog/posts/pico-c-c-development-with-visual-studio-code-vs-code-a-development-container-approach?utm_source=chatgpt.com)

Docker Desktop open hona chahiye aur Docker Engine running hona chahiye.

VS Code terminal mein run karo:

```
docker --version
docker compose version
docker info
```

Agar `docker info` successfully details show karta hai, toh Docker ready hai.

## **4. Create Backend Dockerfile**

File 1

Location: `01.multi-agent-ai-research-system/backened/Dockerfile`

Dockerfile naam ki file banao. Ismein extension nahi honi chahiye.

```

FROM python:3.14-slim

COPY --from=ghcr.io/astral-sh/uv:latest /uv /uvx /bin/

WORKDIR /app

ENV UV_COMPILE_BYTECODE=1
ENV UV_LINK_MODE=copy
ENV PYTHONUNBUFFERED=1

COPY pyproject.toml uv.lock ./

RUN uv sync --frozen --no-dev --no-install-project

COPY app ./app

EXPOSE 8000

CMD ["sh", "-c", "uv run --no-sync uvicorn app.main:app --host 0.0.0.0 --port ${PORT:-8000}"]

```

### **Hindi explanation**

| Code                             | Purpose                                               |
| -------------------------------- | ----------------------------------------------------- |
| `FROM python:3.14-slim`          | Python 3.14 ka lightweight environment use karta hai  |
| `COPY --from=...uv`              | Official uv image se uv executable copy karta hai     |
| `WORKDIR /app`                   | Container ke andar working folder set karta hai       |
| `ENV`                            | Environment configuration set karta hai               |
| `COPY pyproject.toml uv.lock ./` | Dependency files container mein copy karta hai        |
| `RUN uv sync`                    | Python dependencies install karta hai                 |
| `COPY app ./app`                 | Backend source code copy karta hai                    |
| `EXPOSE 8000`                    | Backend ke expected port ko document karta hai        |
| `CMD`                            | Container start hone par FastAPI server run karta hai |

**Important:** Dockerfile Python 3.14 assume karta hai. Agar tumhare `pyproject.toml` mein different Python version required hai, toh `FROM` version uske according change karna hoga.

## **5. Create Backend .dockerignore**

File 2

Location: `backened/.dockerignore`

```

.venv/
__pycache__/
*.pyc
.env
.git/
.pytest_cache/
.ruff_cache/

```

### **Purpose**

Docker build ke time unnecessary files ko image ke context se exclude karta hai.

- `.venv/` local virtual environment ko exclude karega.
- `.env` API keys wali file ko build context se exclude karega.
- `.git/` repository history ko exclude karega.

Backend ki API keys hum Compose ke through container mein environment variables ke roop mein pass karenge.

## **6. Create Frontend Dockerfile**

File 3

Location: `frontend/Dockerfile`

```

FROM node:22-alpine AS build

WORKDIR /app

COPY package*.json ./

RUN npm ci

COPY . .

ARG VITE_API_URL=http://localhost:8000
ENV VITE_API_URL=$VITE_API_URL

RUN npm run build

FROM nginx:alpine

COPY nginx.conf /etc/nginx/conf.d/default.conf

COPY --from=build /app/dist /usr/share/nginx/html

EXPOSE 80

```

### **Hindi explanation**

Ismein two stages hain.

**Stage 1: Build**

- Node.js environment create hota hai.
- `npm ci` package-lock.json ke according dependencies install karta hai.
- React source code copy hota hai.
- `npm run build` production files generate karta hai.

**Stage 2: Production**

- Lightweight Nginx image use hoti hai.
- React ki `dist` files Nginx mein copy hoti hain.
- Nginx frontend serve karta hai.

Isse final frontend image mein Node.js development dependencies rakhne ki zaroorat nahi hoti.

## **7. Create Nginx configuration**

File 4

Location: `frontend/nginx.conf`

```

server {
    listen 80;
    server_name localhost;

    root /usr/share/nginx/html;
    index index.html;

    location / {
        try_files $uri $uri/ /index.html;
    }
}

```

### **Purpose**

Nginx ko batata hai:

- React files kahan hain.
- Website kis port par serve karni hai.
- Agar user React Router ka route open kare, toh `index.html` load karna hai.

For example `/about` ya `/research` direct open karne par 404 nahi aana chahiye.

## **8. Create Frontend .dockerignore**

File 5

Location: `frontend/.dockerignore`

```

node_modules/
dist/
.env
.env.*
.git/
.vscode/

```

Purpose: Local `node_modules`, old production build aur local environment files ko image build context se exclude karna.

## **9. Create Docker Compose**

File 6

Location: `01.multi-agent-ai-research-system/docker-compose.yml`

Ye root folder mein create karna hai, frontend aur backend folders ke bahar.

```

services:
  backend:
    build:
      context: ./backened
      dockerfile: Dockerfile

    ports:
      - "8000:8000"

    env_file:
      - ./backened/.env

  frontend:
    build:
      context: ./frontend
      dockerfile: Dockerfile
      args:
        VITE_API_URL: http://localhost:8000

    ports:
      - "80:80"

    depends_on:
      - backend

```

### **Hindi explanation**

| Code                  | Purpose                                                                  |
| --------------------- | ------------------------------------------------------------------------ |
| `services`            | Containers ki services define karta hai                                  |
| `backend`             | Backend container ka naam                                                |
| `context: ./backened` | Backend Dockerfile aur files ka location                                 |
| `ports: 8000:8000`    | Host port 8000 ko container port 8000 se connect karta hai               |
| `env_file`            | Backend ke environment variables load karta hai                          |
| `frontend`            | Frontend container ka naam                                               |
| `args`                | Frontend build ke time API URL provide karta hai                         |
| `ports: 80:80`        | Website ko host ke port 80 par available karta hai                       |
| `depends_on`          | Compose ko backend service start karne ke order ke baare mein batata hai |

**Note:** `depends_on` backend ke fully ready hone ki guarantee nahi deta. Hum actual API test karenge.

## **10. Check environment files**

Backend `.env`:

`backened/.env`

```
GROQ_API_KEY=your_actual_groq_api_key
TAVILY_API_KEY=your_actual_tavily_api_key
```

Frontend `.env`:

`frontend/.env`

```
VITE_API_URL=http://localhost:8000
```

Frontend Dockerfile mein `VITE_API_URL` build argument se set hota hai. Compose usko build ke time pass karega.

## **11. Build Docker images**

Ab VS Code terminal mein project root folder par jao.

```
cd D:\React\GENAI_projects\01.multi-agent-ai-research-system
```

Agar tumhara actual project path different hai, toh apna path use karna.

Build command:

```
docker compose build
```

### **What happens?**

- Docker backend image build karega.
- Python dependencies install hongi.
- Docker frontend image build karega.
- React production build create hoga.
- Nginx frontend files serve karne ke liye ready hoga.

First build mein internet se base images aur packages download honge, isliye time lag sakta hai.

## **12. Start both containers**

```
docker compose up
```

Docker dono services ko start karega.

Expected services:

- Backend: FastAPI
- Frontend: Nginx

Browser mein open karo:

**Frontend**

React application

Open localhost&#x20;

**Backend Swagger**

FastAPI documentation

Open API docs&#x20;

## **13. Check running containers**

New terminal open karke:

```
docker compose ps
```

Ye tumhe running containers aur ports show karega.

Logs check karne ke liye:

```
docker compose logs
```

Agar backend error aata hai, toh logs se Python, dependencies ya API configuration ki problem identify kar sakte hain.

## **14. Stop containers**

```
docker compose down
```

Ye containers ko stop aur remove karega. Images aur project files normally delete nahi hongi.

Next time start karne ke liye:

```
docker compose up
```

Agar code ya Dockerfile change kiya ho:

```
docker compose up --build
```

## **15. Final Docker folder structure**

**01.multi-agent-ai-research-system/**

frontend/

src/

public/

Dockerfile

nginx.conf

.dockerignore

package.json

package-lock.json

backened/

app/

Dockerfile

.dockerignore

pyproject.toml

uv.lock

.env

docker-compose.yml

README.md

**Beginner ke liye important:** Agar tumhare actual `pyproject.toml`, `main.py`, ya frontend API configuration mein differences hain, toh Docker build/run karte waqt errors aa sakte hain. Isliye pehle backend Dockerfile se start karo aur build test karo; frontend aur Compose files uske baad integrate karo.

Agar tum chaho, next hum **Backend Dockerfile ko line by line Hindi mein samjhenge, create karenge, aur pehla Docker image build karenge**.



short steps =
Why?
- http://localhost – Your Docker frontend served by Nginx.
- http://localhost:5173 – Your Vite development frontend.
- allow_methods=["*"] – Allows POST and other HTTP methods.
- allow_headers=["*"] – Allows headers used by your fetch request.
- allow_credentials=True – Allows credentialed requests if needed.
Make sure you don't have another conflicting CORS middleware configuration.

Step 2: Rebuild the backend Docker image From your project root:
docker compose build backend

Step 3: Restart containers
docker compose up -d


Yes, you can keep your `.env` files for local development, but there is one important difference:

- `.env` contains your actual API keys. Keep it private and never upload it to GitHub.
- `.env.example` contains placeholder values. It helps other developers understand which environment variables are required.

For example:

`backened/.env.example`

```
GROQ_API_KEY=your_groq_api_key
TAVILY_API_KEY=your_tavily_api_key
```

You should have both files locally:

```
backened/
├── .env
└── .env.example

frontend/
├── .env
└── .env.example
```

If you haven't created `.env.example`, create it now. Keep your actual `.env` excluded through `.gitignore`.

# **Next phase: Deploy your project**

We'll deploy your application using **Render + Docker**.

Our deployment architecture:

1. Backend – FastAPI Docker Web Service.
2. Frontend – React + Nginx Docker Web Service.
3. Groq and Tavily API keys – configured in Render environment variables.

## **Step 1: Prepare Dockerfiles for Render**

There is one important change before deployment: Render expects web services to listen on the `PORT` environment variable, which defaults to `10000`.&#x20;

[image](https://www.google.com/s2/favicons?domain=https://render.com\&sz=32)

Render Docs+1



### **1. Backend Dockerfile**

Location: `backened/Dockerfile`

Change:

```
EXPOSE 8000
```

to:

```
EXPOSE 10000
```

Keep your existing CMD:

```
CMD ["sh", "-c", "python -m uvicorn app.main:app --host 0.0.0.0 --port ${PORT:-8000}"]
```

This allows Render to provide its own port, while local Docker continues using port 8000.

### **2. Frontend Nginx configuration**

Location: `frontend/nginx.conf`

Change:

```
listen 80;
```

to:

```
listen 10000;
```

### **3. Frontend Dockerfile**

Location: `frontend/Dockerfile`

Make sure these lines exist:

```
ARG VITE_API_URL=http://localhost:8000
ENV VITE_API_URL=$VITE_API_URL
```

This lets us provide your deployed backend URL when building the frontend.

### **4. Update root Docker Compose**

Because Nginx now listens on port 10000 inside the container, change the frontend port mapping:

```
frontend:
  ports:
    - "80:10000"
```

Your local frontend will still open at `http://localhost`.

## **Step 2: Test locally again**

Run:

```
docker compose down
docker compose build --no-cache
docker compose up -d
```

Verify both services:

```
docker compose ps
```

Test your frontend and backend again.

## **Step 3: Push the updated project to GitHub**

Make sure your repository contains the Dockerfiles and configurations, but does not contain actual `.env` files.

If you haven't pushed yet:

1. Open GitHub Desktop.
2. Review changed files.
3. Confirm `.env` files are excluded.
4. Commit your changes.
5. Push to GitHub.

## **Step 4: Create your backend service on Render**

[Deploy with Render | Pathway](https://images.openai.com/static-rsc-4/TNocGZDalBwkruxrAbO6OqMgEza9_DS4tNnMueATqj-ZtSuMA6-VZGrZAK9bUyMv5SuIqs9zk5D1Nec0GgHPMvUEsQtu4A4kizLRrXHLCzVtqWLTZ0UCd-ICcsLFbAvqyeb_A6cEWKlKsaJppre5sdl02-_jkdgVQaaAe7XltfE?purpose=inline)

[pathway.com](https://pathway.com/developers/user-guide/deployment/render-deploy/?utm_source=chatgpt.com)

1. Open [Render](https://render.com/?utm_source=chatgpt.com).
2. Sign in using GitHub.
3. Click **New → Web Service**.
4. Connect your GitHub repository.
5. Configure these settings:

| Setting         | Value              |
| --------------- | ------------------ |
| Name            | `research-backend` |
| Runtime         | Docker             |
| Branch          | `main`             |
| Root Directory  | `backened`         |
| Dockerfile Path | `./Dockerfile`     |

6\. Under Environment Variables, add:

| Key              | Value                      |
| ---------------- | -------------------------- |
| `GROQ_API_KEY`   | Your actual Groq API key   |
| `TAVILY_API_KEY` | Your actual Tavily API key |

7\. Click **Deploy Web Service**.

Render supports Docker-based web services and environment variables through its dashboard.&#x20;

[image](https://www.google.com/s2/favicons?domain=https://render.com\&sz=32)

Render Docs+2





Important

&#x20;Don't proceed to frontend deployment until the backend deployment succeeds.



## **Our deployment sequence**

1.

   Current

   &#x20;Prepare Docker configuration and GitHub.

2. Deploy FastAPI backend on Render.

3. Copy backend public URL.

4. Update backend CORS with frontend public URL.

5. Deploy React frontend using Docker + Nginx.

6. Test research workflow and SSE streaming online.

**Your next task:** Complete Steps 1–4 and share the backend Render deployment result or any error from its logs. We'll configure the frontend after that.

Great! 🎉 Your backend is deployed on Render. Now let's deploy your **React + Vite frontend using Docker + Nginx on Render**, step by step.

Your deployment architecture will be:

- Frontend: React + Vite + Nginx + Docker
- Backend: FastAPI + Docker + Uvicorn (already deployed)
- AI services: Groq + Tavily (backend environment variables)

## **Step 1: Get your backend URL**

Open your backend service in Render and copy its public URL.

For example:

`https://your-research-backend.onrender.com`

Now check whether the backend is accessible:

`https://your-research-backend.onrender.com/docs`

If Swagger opens, proceed.

## **Step 2: Update frontend environment variable**

Open your project:

```
01.multi-agent-ai-research-system/
└── frontend/
    ├── .env
    ├── .env.example
    ├── Dockerfile
    └── nginx.conf
```

In `frontend/.env.example`, keep the local development URL:

```
VITE_API_URL=http://localhost:8000
```

For the deployed frontend, we'll pass the public backend URL through Render's Docker build configuration.

## **Step 3: Push latest frontend changes to GitHub**

From GitHub Desktop:

1. Review frontend Dockerfile and Nginx config.
2. Confirm your `.env` is excluded.
3. Commit and push the latest code.

Render will use this GitHub repository to build your frontend image.&#x20;

[image](https://www.google.com/s2/favicons?domain=https://render.com\&sz=32)

Render Docs+1



## **Step 4: Create frontend service on Render**

[Deploy with Render | Pathway](https://images.openai.com/static-rsc-4/TNocGZDalBwkruxrAbO6OqMgEza9_DS4tNnMueATqj-ZtSuMA6-VZGrZAK9bUyMv5SuIqs9zk5D1Nec0GgHPMvUEsQtu4A4kizLRrXHLCzVtqWLTZ0UCd-ICcsLFbAvqyeb_A6cEWKlKsaJppre5sdl02-_jkdgVQaaAe7XltfE?purpose=inline)

[pathway.com](https://pathway.com/developers/user-guide/deployment/render-deploy/?utm_source=chatgpt.com)

1. Open [Render Dashboard](https://render.com/?utm_source=chatgpt.com).
2. Click **New → Web Service**.
3. Select your GitHub repository.
4. Configure the settings:

| Setting         | Value               |
| --------------- | ------------------- |
| Name            | `research-frontend` |
| Branch          | `main`              |
| Runtime         | Docker              |
| Root Directory  | `frontend`          |
| Dockerfile Path | `./Dockerfile`      |
| Docker Context  | `.`                 |

Render supports Docker services using a Dockerfile in a subdirectory by configuring the root directory and Dockerfile path.&#x20;

[image](https://www.google.com/s2/favicons?domain=https://render.com\&sz=32)

Render Docs+1



## **Step 5: Configure frontend environment variable**

In Render frontend service → Environment Variables, add:

| Key            | Value                            |
| -------------- | -------------------------------- |
| `VITE_API_URL` | Your actual deployed backend URL |

Example:

```
VITE_API_URL=https://your-research-backend.onrender.com
```

Don't add `/docs` or `/api/research/stream` here unless your frontend code specifically expects a full endpoint URL. Usually the frontend appends its API route itself.

## **Step 6: Deploy**

Click **Deploy Web Service**.

Render will:

- Pull your GitHub code.
- Build your React application with Docker.
- Serve the generated frontend using Nginx.
- Give you a public URL.

[image](https://www.google.com/s2/favicons?domain=https://render.com\&sz=32)

Render Docs+1

## **Step 7: Update backend CORS**

After frontend deployment, copy your new frontend URL, for example:

`https://research-frontend.onrender.com`

Open `backened/app/main.py` and add this origin to the existing CORS list:

```
allow_origins=[    "http://localhost",    "http://localhost:5173",    "https://research-frontend.onrender.com",]
```

Use your real frontend URL, not the example.

Then push the backend change to GitHub and redeploy the backend on Render.

## **Step 8: Final online testing**

Full-stack deployment

Test these:

1. Open your deployed frontend.
2. Submit a research topic.
3. Check Search Agent progress.
4. Check Reader Agent progress.
5. Check Writer and Critic progress.
6. Verify the final report.
7. Verify source links.
8. Check Chrome DevTools → Network to confirm SSE streaming works without CORS errors.

**If you want, share your current&#x20;**`frontend/Dockerfile`**&#x20;and&#x20;**`nginx.conf`**&#x20;before clicking Deploy. I'll verify them for Render to avoid deployment errors.**