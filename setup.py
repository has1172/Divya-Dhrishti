"""
Divya Drishti v2.0 - Setup Configuration
"""

from setuptools import setup, find_packages
import os

# Read README for long description
with open("README.md", "r", encoding="utf-8") as fh:
    long_description = fh.read()

# Read requirements
with open("requirements.txt", "r", encoding="utf-8") as fh:
    requirements = [line.strip() for line in fh if line.strip() and not line.startswith("#")]

setup(
    name="divya-drishti",
    version="2.0.0",
    author="Harsh A. Shah, Monang V. Bhalani",
    author_email="harsh117shah@gmail.com, mbhalani1207@gmail.com",
    description="Physics-Informed AI for Real-Time GPS Spoofing Detection",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/yourusername/Divya_Drishti_v2",
    project_urls={
        "Bug Reports": "https://github.com/yourusername/Divya_Drishti_v2/issues",
        "Source": "https://github.com/yourusername/Divya_Drishti_v2",
        "Documentation": "https://divya-drishti.readthedocs.io",
    },
    packages=find_packages(where="src"),
    package_dir={"": "src"},
    classifiers=[
        "Development Status :: 4 - Beta",
        "Intended Audience :: Science/Research",
        "Topic :: Scientific/Engineering :: Artificial Intelligence",
        "Topic :: Security",
        "License :: OSI Approved :: MIT License",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        "Operating System :: OS Independent",
    ],
    python_requires=">=3.8",
    install_requires=requirements,
    extras_require={
        "dev": [
            "pytest>=7.2.0",
            "pytest-cov>=4.0.0",
            "black>=23.0.0",
            "flake8>=6.0.0",
            "mypy>=1.0.0",
        ],
        "docs": [
            "sphinx>=5.0.0",
            "sphinx-rtd-theme>=1.2.0",
        ],
        "gpu": [
            "torch-cuda>=2.0.0",
        ],
    },
    entry_points={
        "console_scripts": [
            "divya-drishti=scripts.master_pipeline:main",
            "dd-collect=scripts.collect_data:main",
            "dd-train=scripts.train_model:main",
            "dd-detect=scripts.deploy_model:main",
        ],
    },
    include_package_data=True,
    package_data={
        "": ["*.json", "*.yaml", "*.yml"],
    },
    zip_safe=False,
    keywords=[
        "gps spoofing",
        "aircraft security",
        "physics-informed neural network",
        "anomaly detection",
        "uav security",
        "deep learning",
    ],
)
