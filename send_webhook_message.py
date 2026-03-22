import requests
 
webhook_url = "https://discord.com/api/webhooks/1485269567789072466/xgY1uY7W3tX9h1X_4IdyS4ROcJ2Qx39ffM6xIONV9Y_ge8QToD_XqNfjYbBy0sFA276K"
 
def send_webhook_message(message):
    data = {"content": message}
    response = requests.post(webhook_url, json=data)
    if response.status_code == 200:
        print("Message sent successfully!")
    else:
        print(f"Failed to send message: {response.status_code}")
 
# Example usage
send_webhook_message("User 'Alice' joined the voice channel.")
