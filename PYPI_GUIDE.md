# Kryon AI Agent Framework - PyPI Publishing Guide

This guide explains how to build and publish the Kryon AI Agent Framework to PyPI.

## Prerequisites

1. **Install build tools:**
   ```bash
   pip install --upgrade pip build twine
   ```

2. **Create PyPI accounts:**
   - Main PyPI: https://pypi.org/account/register/
   - Test PyPI: https://test.pypi.org/account/register/

3. **Create API tokens:**
   - Go to Account Settings → API tokens
   - Create tokens for both PyPI and Test PyPI

## Build Package

### Clean Previous Builds
```bash
# Remove old build artifacts
rm -rf build/ dist/ *.egg-info/

# On Windows PowerShell:
Remove-Item -Recurse -Force build, dist, *.egg-info -ErrorAction SilentlyContinue
```

### Build Distribution
```bash
# Build wheel and source distribution
python -m build

# This creates:
# - dist/kryon_ai-1.0.0-py3-none-any.whl (wheel)
# - dist/kryon-ai-1.0.0.tar.gz (source)
```

### Verify Build
```bash
# Check package contents
python -m tarfile -l dist/kryon-ai-1.0.0.tar.gz

# Verify package metadata
python -m twine check dist/*
```

## Upload to Test PyPI (Recommended First)

### Configure Test PyPI credentials
```bash
# Create ~/.pypirc file with:
[distutils]
index-servers =
    pypi
    testpypi

[testpypi]
repository = https://test.pypi.org/legacy/
username = __token__
password = <your-test-pypi-token>

[pypi]
repository = https://upload.pypi.org/legacy/
username = __token__
password = <your-pypi-token>
```

### Upload to Test PyPI
```bash
python -m twine upload --repository testpypi dist/*
```

### Test Installation from Test PyPI
```bash
# Install from Test PyPI
pip install --index-url https://test.pypi.org/simple/ --extra-index-url https://pypi.org/simple/ kryon-ai

# Test the installation
python -c "from Kryon import Agent; print('✅ Kryon import successful')"
```

## Upload to Production PyPI

### Final Upload
```bash
# Upload to production PyPI
python -m twine upload dist/*
```

### Verify Publication
```bash
# Install from production PyPI
pip install kryon-ai

# Check package page
# https://pypi.org/project/kryon-ai/
```

## Version Management

### Update Version
1. Edit `pyproject.toml`:
   ```toml
   version = "1.0.1"  # Increment version
   ```

2. Update `CHANGELOG.md`

3. Rebuild and republish

### Version Naming Convention
- **Major.Minor.Patch** (e.g., 1.0.0)
- **Major**: Breaking changes
- **Minor**: New features, backward compatible  
- **Patch**: Bug fixes

## Automated Scripts

### Build Script (build.py)
```python
import subprocess
import sys
import os
import shutil

def clean_build():
    """Clean previous build artifacts."""
    dirs_to_clean = ['build', 'dist', 'Kryon.egg-info']
    
    for dir_name in dirs_to_clean:
        if os.path.exists(dir_name):
            shutil.rmtree(dir_name)
            print(f"✅ Cleaned {dir_name}")

def build_package():
    """Build the package."""
    try:
        subprocess.run([sys.executable, "-m", "build"], check=True)
        print("✅ Package built successfully")
        return True
    except subprocess.CalledProcessError:
        print("❌ Build failed")
        return False

def verify_package():
    """Verify package integrity."""
    try:
        subprocess.run([sys.executable, "-m", "twine", "check", "dist/*"], check=True, shell=True)
        print("✅ Package verification passed")
        return True
    except subprocess.CalledProcessError:
        print("❌ Package verification failed")
        return False

if __name__ == "__main__":
    print("🔨 Building Kryon AI Package...")
    
    clean_build()
    
    if build_package() and verify_package():
        print("🎉 Build completed successfully!")
        print("📦 Ready to upload to PyPI")
    else:
        print("💥 Build failed")
        sys.exit(1)
```

### Upload Script (upload.py)
```python
import subprocess
import sys
import argparse

def upload_to_pypi(test=False):
    """Upload package to PyPI or Test PyPI."""
    repository = "testpypi" if test else "pypi"
    
    try:
        cmd = [sys.executable, "-m", "twine", "upload"]
        if test:
            cmd.extend(["--repository", "testpypi"])
        cmd.append("dist/*")
        
        subprocess.run(cmd, check=True)
        
        repo_name = "Test PyPI" if test else "PyPI"
        print(f"✅ Successfully uploaded to {repo_name}")
        
        if test:
            print("🧪 Test installation:")
            print("pip install --index-url https://test.pypi.org/simple/ --extra-index-url https://pypi.org/simple/ kryon-ai")
        else:
            print("🎉 Production installation:")
            print("pip install kryon-ai")
            
        return True
        
    except subprocess.CalledProcessError:
        print(f"❌ Upload failed")
        return False

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Upload Kryon AI to PyPI")
    parser.add_argument("--test", action="store_true", help="Upload to Test PyPI")
    
    args = parser.parse_args()
    
    repo_name = "Test PyPI" if args.test else "Production PyPI"
    print(f"🚀 Uploading Kryon AI to {repo_name}...")
    
    if upload_to_pypi(test=args.test):
        print("🎉 Upload completed successfully!")
    else:
        print("💥 Upload failed")
        sys.exit(1)
```

## Quick Commands

### Complete Build and Test Upload
```bash
# Clean, build, and upload to test PyPI
python build.py && python upload.py --test
```

### Production Release
```bash
# Clean, build, and upload to production PyPI
python build.py && python upload.py
```

### One-liner for Testing
```bash
# PowerShell
rm -rf build,dist,*.egg-info; python -m build; python -m twine upload --repository testpypi dist/*

# Command Prompt
rmdir /s build dist & python -m build & python -m twine upload --repository testpypi dist/*
```

## Troubleshooting

### Common Issues

1. **"File already exists" error:**
   - Increment version in `pyproject.toml`
   - Cannot reupload same version

2. **Authentication error:**
   - Check API tokens
   - Verify ~/.pypirc configuration

3. **Package validation fails:**
   - Check README.md format
   - Verify all required files exist

4. **Import errors after installation:**
   - Check package structure in `pyproject.toml`
   - Verify MANIFEST.in includes necessary files

### Verification Checklist

Before uploading:
- [ ] Version incremented
- [ ] CHANGELOG.md updated
- [ ] All tests pass
- [ ] README.md updated
- [ ] License file exists
- [ ] Build artifacts clean
- [ ] Package verification passes
- [ ] Test PyPI upload successful

## Post-Publication

1. **Update documentation:**
   - GitHub repository README
   - Documentation links
   - Installation instructions

2. **Create GitHub release:**
   - Tag version
   - Release notes
   - Upload build artifacts

3. **Announce release:**
   - Social media
   - Community forums
   - Documentation sites

## Maintenance

### Regular Tasks
- Monitor download statistics
- Respond to issues
- Update dependencies
- Security updates
- Documentation updates

### Version Support
- Maintain backward compatibility
- Deprecation warnings for major changes
- Clear migration guides for breaking changes