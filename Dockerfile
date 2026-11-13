# syntax=docker/dockerfile:1

# Hugo with Go and Git, for the Hextra Hugo module.
FROM hugomods/hugo:go-git-0.147.9 AS builder
ARG TARGETARCH

# The Tailwind CSS standalone CLI, which Hugo's css.TailwindCSS runs.
ARG TAILWIND_VERSION=4.3.5
ARG TAILWIND_SHA256_AMD64=bb050edd13f15006d872a9bb1772b908618a8df6806d30bf095cba26a09e640b
ARG TAILWIND_SHA256_ARM64=564dad3028c029b0c69042c66a7a79873ed7289b73fcb7b37973fbf79cb9a32f
RUN set -eu; \
    case "$TARGETARCH" in \
      amd64) arch=x64; sum=$TAILWIND_SHA256_AMD64 ;; \
      arm64) arch=arm64; sum=$TAILWIND_SHA256_ARM64 ;; \
      *) echo "unsupported architecture: $TARGETARCH" >&2; exit 1 ;; \
    esac; \
    wget -qO /usr/local/bin/tailwindcss \
      "https://github.com/tailwindlabs/tailwindcss/releases/download/v${TAILWIND_VERSION}/tailwindcss-linux-${arch}-musl"; \
    echo "$sum  /usr/local/bin/tailwindcss" | sha256sum -c -; \
    chmod +x /usr/local/bin/tailwindcss

WORKDIR /src
COPY . .
# Fetches the profile and featured works from defter.
RUN hugo --minify

FROM caddy:2.9-alpine AS runner
COPY --from=builder /src/public /srv
COPY Caddyfile /etc/caddy/Caddyfile

EXPOSE 3000
CMD ["caddy", "run", "--config", "/etc/caddy/Caddyfile", "--adapter", "caddyfile"]
