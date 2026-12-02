.PHONY: help cluster cluster-ingress delete lab verify solve verify-completed lint new break-scheduler fix-scheduler

help: ## Show this help
	@grep -E '^[a-z-]+:.*##' $(MAKEFILE_LIST) | awk -F':.*## ' '{printf "  make %-18s %s\n", $$1, $$2}'

cluster: ## Create the kind cluster (1 control plane + 2 workers) with metrics-server
	@bash scripts/setup-cluster.sh

cluster-ingress: ## Same as cluster, plus ingress-nginx (lab 11)
	@WITH_INGRESS=1 bash scripts/setup-cluster.sh

delete: ## Delete the kind cluster
	kind delete cluster --name cka

lab: ## Build the starting state of a lab: make lab L=03
	@bash scripts/run-lab.sh $(L) setup

verify: ## Check a lab against the live cluster: make verify L=03
	@bash scripts/run-lab.sh $(L) verify

solve: ## Replay my committed solution: make solve L=03
	@bash scripts/run-lab.sh $(L) solve

verify-completed: ## Rebuild and verify every lab in completed.txt (what CI runs)
	@bash scripts/verify-completed.sh

lint: ## Lint YAML, shell scripts and manifests locally
	yamllint -c .yamllint.yml .
	shellcheck -S warning scripts/*.sh labs/*/*/*.sh
	find labs projects -path '*/manifests/*' \( -name '*.yaml' -o -name '*.yml' \) ! -name 'kustomization.y*ml' | xargs -r kubeconform -strict -ignore-missing-schemas -summary

new: ## Create a new lab: make new DIR=labs/2-intermediate NAME=17-topic TITLE="Title"
	@bash scripts/new-lab.sh $(DIR) $(NAME) "$(TITLE)"

break-scheduler: ## Lab 16, incident 5: break the scheduler static pod on purpose
	@docker exec cka-control-plane sed -i 's#- kube-scheduler$$#- kube-schedulerr#' /etc/kubernetes/manifests/kube-scheduler.yaml
	@echo "The scheduler is broken. Find out why new pods stay Pending."

fix-scheduler: ## Emergency undo for break-scheduler (try to fix it yourself first)
	@docker exec cka-control-plane sed -i 's#- kube-schedulerr$$#- kube-scheduler#' /etc/kubernetes/manifests/kube-scheduler.yaml
