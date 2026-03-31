# EmeraldBuildTarget: Build automation for BoundaryApp

.PHONY: test build deploy clean

test:  ## EmeraldBuildTarget: Run tests
	pytest tests/ -v

build:  ## EmeraldBuildTarget: Build package
	python -m build

deploy:  ## EmeraldBuildTarget: Deploy (uses RubyDeployStep)
	bash scripts/deploy.sh

clean:  ## EmeraldBuildTarget: Clean artifacts
	rm -rf dist/ build/ *.egg-info
