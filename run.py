import subprocess
import time
import os
import sys

def run_servers():
    print("🌱 Starting EcoTrack AI...")
    print("=" * 50)
    
    # Change to backend directory and start Flask server
    backend_dir = os.path.join(os.getcwd(), 'backend')
    
    try:
        print("🚀 Starting Backend Server...")
        backend_process = subprocess.Popen(
            [sys.executable, 'app.py'],
            cwd=backend_dir,
            creationflags=subprocess.CREATE_NEW_CONSOLE if os.name == 'nt' else 0
        )
        
        print("⏳ Waiting for backend to initialize...")
        time.sleep(3)
        
        print("🎨 Starting Frontend Server...")
        frontend_process = subprocess.Popen(
            ['npm', 'run', 'dev'],
            cwd=os.getcwd(),
            creationflags=subprocess.CREATE_NEW_CONSOLE if os.name == 'nt' else 0
        )
        
        print("\n✅ EcoTrack AI is starting up!")
        print("🔗 Backend: http://localhost:5000")
        print("🌐 Frontend: http://localhost:5173")
        print("\n📝 Press Ctrl+C to stop both servers")
        
        # Keep the script running
        try:
            while True:
                time.sleep(1)
        except KeyboardInterrupt:
            print("\n🛑 Stopping servers...")
            backend_process.terminate()
            frontend_process.terminate()
            print("✅ Servers stopped successfully!")
            
    except Exception as e:
        print(f"❌ Error starting servers: {e}")

if __name__ == "__main__":
    run_servers()