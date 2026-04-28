import asyncio
import websockets

# Set to keep track of connected phones/displays
clients = set()

async def handler(websocket):
    clients.add(websocket)
    print("\n[+] Phone connected to the hologram server!")
    try:
        async for message in websocket:
            pass # We only send data TO the phone, not receive
    finally:
        clients.remove(websocket)
        print("[-] Phone disconnected.")

async def trigger_animation():
    """Simple terminal menu to test switching videos."""
    await asyncio.sleep(1) # Give the server a second to start
    print("\n--- Hologram Control Panel ---")
    print("Type a state and press Enter: idle, talking, success, error")
    
    # Run a continuous loop to accept terminal commands
    while True:
        state = await asyncio.to_thread(input, "Command > ")
        state = state.strip().lower()
        
        if state in ['idle', 'talking', 'success', 'error']:
            if clients:
                for client in clients:
                    await client.send(state)
            else:
                print("Wait! No phone is connected yet.")
        else:
            print("Invalid command. Use: idle, talking, success, error")

async def main():
    # Start the WebSocket server on port 8765
    # "0.0.0.0" allows devices on your local Wi-Fi network to connect
    async with websockets.serve(handler, "0.0.0.0", 8765):
        await trigger_animation()

if __name__ == "__main__":
    asyncio.run(main())