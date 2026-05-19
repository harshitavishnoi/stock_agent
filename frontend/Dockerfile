# =================================================
# StockAI Frontend — Next.js 15 (Development image)
# =================================================
# Used by docker-compose for hot-reload dev.
# For production, swap to a multi-stage build using `next build` + `next start`.
# =================================================

FROM node:20-alpine

WORKDIR /app

# Install dependencies first (better layer caching)
COPY package.json package-lock.json* ./
RUN if [ -f package-lock.json ]; then npm ci; else npm install; fi

# Copy source
COPY . .

EXPOSE 3000

ENV NODE_ENV=development
ENV NEXT_TELEMETRY_DISABLED=1

CMD ["npm", "run", "dev"]
