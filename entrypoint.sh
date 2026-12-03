#!/bin/sh
cd "$(dirname "$0")"
P=${PORT:-8080}
cat > /tmp/config.json <<EOF
{"log":{"loglevel":"warning"},"inbounds":[{"port":$P,"protocol":"vless","settings":{"clients":[{"id":"$UUID"}],"decryption":"none"},"streamSettings":{"network":"ws","wsSettings":{"path":"/ray"}}}],"outbounds":[{"protocol":"freedom"}]}
EOF
exec ./xray run -config /tmp/config.json
