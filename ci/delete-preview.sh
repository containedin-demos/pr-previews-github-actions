API=https://api.containedin.com/v1
AUTH="Authorization: Bearer $CONTAINEDIN_API_KEY"
for ID in $(curl -sSf -G "$API/sandboxes" -H "$AUTH" \
              --data-urlencode "metadata=name=pr-$PR_NUMBER" | jq -r '.items[].id'); do
  curl -sS -X DELETE "$API/sandboxes/$ID" -H "$AUTH"
done
