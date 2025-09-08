"""
Setup script for Ollama and DeepSeek model
"""
import subprocess
import sys
import time
import requests
import config

def check_ollama_installed():
    """Check if Ollama is installed"""
    try:
        result = subprocess.run(['ollama', '--version'], capture_output=True, text=True)
        if result.returncode == 0:
            print(f"✓ Ollama is installed: {result.stdout.strip()}")
            return True
        else:
            print("✗ Ollama is not installed")
            return False
    except FileNotFoundError:
        print("✗ Ollama is not installed")
        return False

def check_ollama_running():
    """Check if Ollama service is running"""
    try:
        response = requests.get(f"{config.OLLAMA_BASE_URL}/api/tags", timeout=5)
        if response.status_code == 200:
            print("✓ Ollama service is running")
            return True
        else:
            print("✗ Ollama service is not responding")
            return False
    except Exception as e:
        print(f"✗ Ollama service is not running: {str(e)}")
        return False

def list_available_models():
    """List available models in Ollama"""
    try:
        response = requests.get(f"{config.OLLAMA_BASE_URL}/api/tags", timeout=10)
        if response.status_code == 200:
            models = response.json().get('models', [])
            print(f"\nAvailable models ({len(models)}):")
            for model in models:
                name = model.get('name', 'unknown')
                size = model.get('size', 0)
                size_gb = size / (1024**3) if size > 0 else 0
                print(f"  - {name} ({size_gb:.1f} GB)")
            return [model.get('name', '') for model in models]
        else:
            print("Failed to get model list")
            return []
    except Exception as e:
        print(f"Error getting model list: {str(e)}")
        return []

def pull_gemma_model():
    """Pull the Gemma model"""
    model_name = config.OLLAMA_MODEL
    print(f"\nPulling {model_name} model...")
    print("This may take a while depending on your internet connection...")
    
    try:
        # Use ollama pull command
        result = subprocess.run(['ollama', 'pull', model_name], 
                              capture_output=True, text=True, timeout=1800)  # 30 min timeout
        
        if result.returncode == 0:
            print(f"✓ Successfully pulled {model_name}")
            return True
        else:
            print(f"✗ Failed to pull {model_name}")
            print(f"Error: {result.stderr}")
            return False
    except subprocess.TimeoutExpired:
        print("✗ Model pull timed out")
        return False
    except Exception as e:
        print(f"✗ Error pulling model: {str(e)}")
        return False

def test_model():
    """Test the Gemma model"""
    model_name = config.OLLAMA_MODEL
    print(f"\nTesting {model_name} model...")
    
    try:
        # Test with a simple prompt
        test_data = {
            "model": model_name,
            "prompt": "Hello, can you help me?",
            "stream": False
        }
        
        response = requests.post(f"{config.OLLAMA_BASE_URL}/api/generate", 
                               json=test_data, timeout=30)
        
        if response.status_code == 200:
            result = response.json()
            answer = result.get('response', '')
            print(f"✓ Model test successful")
            print(f"Test response: {answer[:100]}...")
            return True
        else:
            print(f"✗ Model test failed: {response.status_code}")
            return False
    except Exception as e:
        print(f"✗ Model test error: {str(e)}")
        return False

def main():
    """Main setup function"""
    print("=== Ollama and Gemma Setup ===\n")
    
    # Check if Ollama is installed
    if not check_ollama_installed():
        print("\nOllama is not installed. Please install it first:")
        print("Visit: https://ollama.ai/download")
        print("\nWindows: Download and run the installer")
        print("macOS: brew install ollama")
        print("Linux: curl -fsSL https://ollama.ai/install.sh | sh")
        return False
    
    # Check if Ollama is running
    if not check_ollama_running():
        print("\nOllama is not running. Please start it:")
        print("Run: ollama serve")
        print("Or start it as a service on your system")
        return False
    
    # List available models
    available_models = list_available_models()
    
    # Check if Gemma model is already available
    model_name = config.OLLAMA_MODEL
    if model_name in available_models:
        print(f"\n✓ {model_name} is already available")
    else:
        print(f"\n{model_name} is not available. Available alternatives:")
        gemma_models = [m for m in available_models if 'gemma' in m.lower()]
        if gemma_models:
            for model in gemma_models:
                print(f"  - {model}")
        else:
            print("  No Gemma models found. Will attempt to pull the model.")
        
        # Ask user if they want to pull the model
        response = input(f"\nDo you want to pull {model_name}? (y/n): ").strip().lower()
        if response in ['y', 'yes']:
            if not pull_gemma_model():
                return False
        else:
            print("Model pull skipped. Please install the model manually:")
            print(f"Run: ollama pull {model_name}")
            return False
    
    # Test the model
    if not test_model():
        return False
    
    print("\n✓ Setup completed successfully!")
    print("\nYou can now run the RAG system:")
    print("python main.py")
    return True

if __name__ == "__main__":
    main() 