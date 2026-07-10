"""
DevOps Starter

A hands-on DevOps toolkit and learning project covering:

- Linux Administration
- Git & GitHub
- GitHub Actions (CI/CD)
- Docker
- Kubernetes
- Terraform
- AWS
- Python Automation
- Shell Scripting
- Monitoring & Logging

Author: Wale Adebayo
Repository: devops-starter
"""

__version__ = "0.1.0"
__author__ = "Wale Adebayo"
__license__ = "MIT"

# Linux
from .linux import (
    LinuxManager,
    FileSystemTools,
    UserManager,
)

# Git
from .git import (
    GitManager,
    RepositoryManager,
)

# GitHub
from .github import (
    GitHubManager,
    GitHubActions,
)

# Docker
from .docker import (
    DockerManager,
    DockerImage,
    DockerContainer,
)

# Kubernetes
from .kubernetes import (
    KubernetesManager,
    DeploymentManager,
)

# Terraform
from .terraform import (
    TerraformManager,
)

# AWS
from .aws import (
    AWSManager,
)

# Networking
from .networking import (
    NetworkTools,
)

# Monitoring
from .monitoring import (
    LogAnalyzer,
    HealthCheck,
)

# Utilities
from .utils import (
    ConfigLoader,
    Logger,
)

__all__ = [
    "LinuxManager",
    "FileSystemTools",
    "UserManager",

    "GitManager",
    "RepositoryManager",

    "GitHubManager",
    "GitHubActions",

    "DockerManager",
    "DockerImage",
    "DockerContainer",

    "KubernetesManager",
    "DeploymentManager",

    "TerraformManager",

    "AWSManager",

    "NetworkTools",

    "LogAnalyzer",
    "HealthCheck",

    "ConfigLoader",
    "Logger",
]