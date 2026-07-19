import sys
import os

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

port = int(os.environ.get('PORT', 8000))

if __name__ == '__main__':
    try:
        from uvicorn.main import main
        sys.argv = ['uvicorn', 'app.main:app', '--host', '0.0.0.0', '--port', str(port), '--workers', '1']
        main()
    except ImportError as e:
        print(f"Import error: {e}")
        print("Trying to install dependencies...")
        import subprocess
        subprocess.check_call([sys.executable, '-m', 'pip', 'install', '-r', 'requirements.txt'])
        from uvicorn.main import main
        sys.argv = ['uvicorn', 'app.main:app', '--host', '0.0.0.0', '--port', str(port), '--workers', '1']
        main()