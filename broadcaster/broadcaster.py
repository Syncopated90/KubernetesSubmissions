import asyncio
import nats
import requests
import json
import os

def send_discord_msg(msg):
    print(type(msg))
    print(f'Message:\n{msg}\n')
    webhook = os.environ.get("DISCORD_WEBHOOK")
    payload = {'content': msg.data.decode()}

    print(msg.data.decode())
    #message = json.dumps({'content': msg})
    r = requests.post(webhook, json= payload)

    # if the returned status code is not 200 (OK), it means there's an error
    if r.status_code != 200:
        # log the error so we know our post request was failed and react accordingly
        return f'Failed to send message, returned status code: {r.status_code}'
    else:
        return "Success in discord messaging"

async def main():
    async def msg_handler(msg):
        print(type(msg))
        print(msg)
        print(f"broadcaster received: {msg.data.decode()}")
        print(send_discord_msg(msg))

    nc = await nats.connect("nats://my-nats.nats.svc.cluster.local:4222")
    print("connected to nats")
    sub = await nc.subscribe("dwk-nats", cb = msg_handler, queue="broadcasters")
    while True:
        await asyncio.sleep(1)
        
if __name__ == '__main__':
    asyncio.run(main())