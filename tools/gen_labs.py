"""Generates the lab folders (README, setup.sh, verify.sh) from one definition list.
Run once to scaffold; after that the files in labs/ are edited by hand and this script is not rerun
on a lab that already has my own notes (it skips folders whose README contains '<!-- mine -->')."""
import os, textwrap, json

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LEVEL = {1: "1-beginner", 2: "2-intermediate", 3: "3-advanced"}
LVL_NAME = {1: "🟢 Beginner", 2: "🟡 Intermediate", 3: "🔴 Advanced"}

LABS = []
def lab(**k): LABS.append(k)

# ---------------------------------------------------------------- BEGINNER
lab(n="01", lvl=1, slug="pods-and-workloads", title="Pods, ReplicaSets and Deployments", dom="Workloads & Scheduling (15 %)", mins=45,
    why="Everything in Kubernetes ends up as a pod. Knowing how pods, ReplicaSets and Deployments relate is the base for every other lab.",
    scenario="Namespace `lab-01` contains a broken pod and a ReplicaSet with a wrong image. Fix them and create a Deployment the way you would on the exam: imperative commands first, YAML only when needed.",
    tasks=[
      "Create a pod `nginx` with image `nginx:1.27` in `lab-01`.",
      "Pod `redis` runs the misspelled image `redis123`. Change it to `redis:7` so the pod becomes Ready.",
      "ReplicaSet `web-rs` uses the image `busybox777`. Fix the template to use `busybox:1.36` and make sure all 3 pods run the new image.",
      "Scale `web-rs` to 4 replicas.",
      "Create a Deployment `frontend` with image `nginx:1.27` and 3 replicas.",
      "Update `frontend` to `nginx:1.27-alpine`, then roll it back to the previous revision.",
    ],
    setup="""
reset_ns lab-01
kubectl -n lab-01 run redis --image=redis123 >/dev/null
cat <<'Y' | kubectl apply -f - >/dev/null
apiVersion: apps/v1
kind: ReplicaSet
metadata: {name: web-rs, namespace: lab-01}
spec:
  replicas: 3
  selector: {matchLabels: {app: web-rs}}
  template:
    metadata: {labels: {app: web-rs}}
    spec:
      containers:
      - name: busybox
        image: busybox777
        command: ["sh", "-c", "sleep 3600"]
Y
info "lab-01 is ready: kubectl -n lab-01 get all"
""",
    checks=[
      ("Pod nginx runs nginx:1.27", '[ "$(jp -n lab-01 pod nginx "{.spec.containers[0].image}")" = "nginx:1.27" ]'),
      ("Pod redis uses redis:7 and is Ready", '[ "$(jp -n lab-01 pod redis "{.spec.containers[0].image}")" = "redis:7" ] && ready -n lab-01 redis'),
      ("web-rs template uses busybox:1.36", '[ "$(jp -n lab-01 rs web-rs "{.spec.template.spec.containers[0].image}")" = "busybox:1.36" ]'),
      ("All web-rs pods run busybox:1.36", '[ -z "$(kubectl -n lab-01 get pods -l app=web-rs -o jsonpath="{.items[*].spec.containers[0].image}" | tr " " "\\n" | grep -vx busybox:1.36)" ]'),
      ("web-rs has 4 replicas", '[ "$(jp -n lab-01 rs web-rs "{.spec.replicas}")" = "4" ]'),
      ("Deployment frontend has 3 replicas", '[ "$(jp -n lab-01 deploy frontend "{.spec.replicas}")" = "3" ]'),
      ("frontend was rolled back to nginx:1.27", '[ "$(jp -n lab-01 deploy frontend "{.spec.template.spec.containers[0].image}")" = "nginx:1.27" ] && [ "$(jp -n lab-01 deploy frontend "{.metadata.annotations.deployment\\.kubernetes\\.io/revision}")" -ge 3 ]'),
    ],
    docs=["https://kubernetes.io/docs/concepts/workloads/pods/", "https://kubernetes.io/docs/concepts/workloads/controllers/deployment/", "https://kubernetes.io/docs/reference/kubectl/quick-reference/"])

lab(n="02", lvl=1, slug="namespaces-and-services", title="Namespaces and Services", dom="Services & Networking (20 %)", mins=40,
    why="Services give pods a stable address. Most exam troubleshooting tasks end with a Service that has no endpoints.",
    scenario="An app runs in `lab-02`. Expose it in three ways and prove that DNS works across namespaces.",
    tasks=[
      "Expose Deployment `web` (port 8080) as a ClusterIP Service `web-svc` on port 80, targetPort 8080.",
      "Create a NodePort Service `web-np` for `web`: port 80, targetPort 8080, nodePort 30080.",
      "Create namespace `lab-02-client` and a pod `client` (busybox:1.36, `sleep 3600`) in it.",
      "From `client`, resolve `web-svc.lab-02` with nslookup and save the output to `lab-02/evidence/nslookup.txt` in this repo.",
      "Service `broken-svc` has no endpoints. Find out why and fix it without touching the Deployment.",
    ],
    setup="""
reset_ns lab-02
kubectl -n lab-02 create deployment web --image=registry.k8s.io/e2e-test-images/agnhost:2.53 --replicas=2 -- /agnhost netexec --http-port=8080 >/dev/null
kubectl -n lab-02 create service clusterip broken-svc --tcp=80:8080 >/dev/null
kubectl -n lab-02 patch svc broken-svc -p '{"spec":{"selector":{"app":"wbe"}}}' >/dev/null
kubectl delete ns lab-02-client --ignore-not-found >/dev/null
info "lab-02 is ready: kubectl -n lab-02 get deploy,svc,ep"
""",
    checks=[
      ("web-svc is ClusterIP 80 -> 8080", '[ "$(jp -n lab-02 svc web-svc "{.spec.type} {.spec.ports[0].port} {.spec.ports[0].targetPort}")" = "ClusterIP 80 8080" ]'),
      ("web-svc has 2 endpoints", '[ "$(kubectl -n lab-02 get endpointslices -l kubernetes.io/service-name=web-svc -o jsonpath="{.items[*].endpoints[*].addresses[0]}" | wc -w)" -ge 2 ]'),
      ("web-np uses nodePort 30080", '[ "$(jp -n lab-02 svc web-np "{.spec.type} {.spec.ports[0].nodePort}")" = "NodePort 30080" ]'),
      ("client pod exists in lab-02-client", 'kubectl -n lab-02-client get pod client'),
      ("client can reach web-svc.lab-02", 'kubectl -n lab-02-client exec client -- wget -qO- -T3 web-svc.lab-02 '),
      ("nslookup evidence saved", '[ -s labs/1-beginner/02-namespaces-and-services/evidence/nslookup.txt ]'),
      ("broken-svc has endpoints", '[ -n "$(kubectl -n lab-02 get endpointslices -l kubernetes.io/service-name=broken-svc -o jsonpath="{.items[*].endpoints[*].addresses[0]}")" ]'),
    ],
    docs=["https://kubernetes.io/docs/concepts/services-networking/service/", "https://kubernetes.io/docs/concepts/services-networking/dns-pod-service/"])

lab(n="03", lvl=1, slug="scheduling", title="Labels, taints, tolerations and node affinity", dom="Workloads & Scheduling (15 %)", mins=50,
    why="Placing pods on the right nodes is daily work: GPU nodes, dedicated nodes, spreading replicas. The exam tests taints, tolerations and affinity every time.",
    scenario="Worker 2 is reserved for a special team and is tainted. Place workloads correctly.",
    tasks=[
      "Label worker 1 (`cka-worker`) with `disk=ssd`.",
      "Create pod `fast` (nginx:1.27) in `lab-03` that must run on a node with `disk=ssd` (use nodeAffinity, not nodeName).",
      "Worker 2 has the taint `team=blue:NoSchedule`. Create pod `blue` (nginx:1.27) in `lab-03` that tolerates it and runs on worker 2.",
      "Create Deployment `spread` (nginx:1.27, 2 replicas) whose pods never land on the same node (podAntiAffinity on hostname).",
      "Find all pods in `lab-03-data` with labels `env=prod` and `tier=db` and write their names to `lab-03/evidence/prod-db.txt`.",
    ],
    setup="""
reset_ns lab-03
reset_ns lab-03-data
kubectl label node "$W1" disk- >/dev/null 2>&1 || true
kubectl taint node "$W2" team- >/dev/null 2>&1 || true
kubectl taint node "$W2" team=blue:NoSchedule >/dev/null
for p in "a env=prod,tier=db" "b env=dev,tier=db" "c env=prod,tier=web" "d env=prod,tier=db"; do
  set -- $p; kubectl -n lab-03-data run "db-$1" --image=busybox:1.36 --labels="$2" -- sleep 3600 >/dev/null
done
info "lab-03 is ready. Note: $W2 is tainted team=blue:NoSchedule"
""",
    checks=[
      ("cka-worker has disk=ssd", '[ "$(jp node "$W1" "{.metadata.labels.disk}")" = "ssd" ]'),
      ("fast uses required nodeAffinity on disk=ssd", 'kubectl -n lab-03 get pod fast -o json | grep -q "requiredDuringSchedulingIgnoredDuringExecution" && kubectl -n lab-03 get pod fast -o json | grep -q "\\"disk\\""'),
      ("fast runs on cka-worker", '[ "$(jp -n lab-03 pod fast "{.spec.nodeName}")" = "$W1" ]'),
      ("blue tolerates team=blue", '[ "$(jp -n lab-03 pod blue "{.spec.tolerations[?(@.key==\\"team\\")].value}")" = "blue" ]'),
      ("blue runs on cka-worker2", '[ "$(jp -n lab-03 pod blue "{.spec.nodeName}")" = "$W2" ]'),
      ("spread uses podAntiAffinity", 'kubectl -n lab-03 get deploy spread -o json | grep -q podAntiAffinity'),
      ("spread pods are on different nodes", '[ "$(kubectl -n lab-03 get pods -l app=spread -o jsonpath="{.items[*].spec.nodeName}" | tr " " "\\n" | sort -u | grep -c .)" -ge 2 ]'),
      ("prod-db.txt lists db-a and db-d only", 'f=labs/1-beginner/03-scheduling/evidence/prod-db.txt; grep -q db-a "$f" && grep -q db-d "$f" && ! grep -q db-b "$f" && ! grep -q db-c "$f"'),
    ],
    docs=["https://kubernetes.io/docs/concepts/scheduling-eviction/taint-and-toleration/", "https://kubernetes.io/docs/concepts/scheduling-eviction/assign-pod-node/"])

lab(n="04", lvl=1, slug="resources-daemonsets-static-pods", title="Resources, DaemonSets, static pods and PriorityClasses", dom="Workloads & Scheduling (15 %)", mins=50,
    why="Requests and limits decide where pods fit and who gets killed first. DaemonSets and static pods are how the cluster itself runs.",
    scenario="Namespace `lab-04` needs guard rails, a node agent and a priority setup.",
    tasks=[
      "Create pod `limited` (nginx:1.27) with requests cpu 100m / memory 64Mi and limits cpu 200m / memory 128Mi.",
      "Create a LimitRange `defaults` in `lab-04` giving containers a default request of cpu 50m and memory 32Mi.",
      "Create a ResourceQuota `quota` in `lab-04`: max 10 pods, requests.cpu 2, limits.memory 2Gi.",
      "Create a DaemonSet `node-agent` (busybox:1.36, `sleep 3600`) that runs on every node, including the control plane.",
      "Create a PriorityClass `high-priority` with value 100000 and a pod `important` (nginx:1.27) in `lab-04` that uses it.",
      "Create a static pod `static-web` (nginx:1.27) on the control plane node. On kind: `docker exec -it cka-control-plane bash` and write the manifest to `/etc/kubernetes/manifests/`.",
    ],
    setup="""
reset_ns lab-04
kubectl delete priorityclass high-priority --ignore-not-found >/dev/null
docker exec "$CP" rm -f /etc/kubernetes/manifests/static-web.yaml 2>/dev/null || true
info "lab-04 is ready"
""",
    checks=[
      ("limited has requests and limits", '[ "$(jp -n lab-04 pod limited "{.spec.containers[0].resources.requests.cpu} {.spec.containers[0].resources.limits.memory}")" = "100m 128Mi" ]'),
      ("LimitRange defaults exists with 50m default request", '[ "$(jp -n lab-04 limitrange defaults "{.spec.limits[0].defaultRequest.cpu}")" = "50m" ]'),
      ("ResourceQuota allows 10 pods", '[ "$(jp -n lab-04 resourcequota quota "{.spec.hard.pods}")" = "10" ]'),
      ("node-agent runs on all 3 nodes", '[ "$(jp -n lab-04 ds node-agent "{.status.numberReady}")" = "$(kubectl get nodes --no-headers | wc -l)" ]'),
      ("PriorityClass high-priority = 100000", '[ "$(jp priorityclass high-priority "{.value}")" = "100000" ]'),
      ("important uses high-priority", '[ "$(jp -n lab-04 pod important "{.spec.priorityClassName}")" = "high-priority" ]'),
      ("static-web mirror pod exists", 'kubectl get pods -A --no-headers | grep -q "static-web-$CP"'),
    ],
    docs=["https://kubernetes.io/docs/concepts/configuration/manage-resources-containers/", "https://kubernetes.io/docs/concepts/workloads/controllers/daemonset/", "https://kubernetes.io/docs/tasks/configure-pod-container/static-pod/"])

lab(n="05", lvl=1, slug="logging-and-monitoring", title="Logging and monitoring", dom="Troubleshooting (30 %)", mins=30,
    why="Before you fix anything you have to see it: logs, events and resource usage.",
    scenario="Several apps in `lab-05` print messages. Find the right information fast and save it as evidence.",
    tasks=[
      "Pod `payments` writes an error line about a user. Save that user name to `lab-05/evidence/user.txt`.",
      "Pod `shop` has two containers. Save the last line of container `db`'s log to `lab-05/evidence/db.txt`.",
      "Save the name of the pod in `lab-05` that uses the most CPU (kubectl top) to `lab-05/evidence/top-pod.txt`.",
      "Save all Warning events in `lab-05`, sorted by time, to `lab-05/evidence/events.txt`.",
    ],
    setup="""
reset_ns lab-05
kubectl -n lab-05 run payments --image=busybox:1.36 -- sh -c 'echo "ERROR user=anna.k payment declined"; sleep 3600' >/dev/null
cat <<'Y' | kubectl apply -f - >/dev/null
apiVersion: v1
kind: Pod
metadata: {name: shop, namespace: lab-05}
spec:
  containers:
  - {name: web, image: nginx:1.27}
  - {name: db, image: busybox:1.36, command: ["sh", "-c", "echo starting; echo order 4711 stored; sleep 3600"]}
Y
kubectl -n lab-05 run burner --image=busybox:1.36 -- sh -c 'while true; do :; done' >/dev/null
kubectl -n lab-05 run missing --image=does-not-exist:1.0 >/dev/null
info "lab-05 is ready. Give metrics-server a minute before kubectl top."
""",
    checks=[
      ("user.txt contains anna.k", 'grep -q anna.k labs/1-beginner/05-logging-and-monitoring/evidence/user.txt'),
      ("db.txt contains the last db log line", 'grep -q "order 4711 stored" labs/1-beginner/05-logging-and-monitoring/evidence/db.txt'),
      ("top-pod.txt names burner", 'grep -q burner labs/1-beginner/05-logging-and-monitoring/evidence/top-pod.txt'),
      ("events.txt has Warning events", 'grep -q Warning labs/1-beginner/05-logging-and-monitoring/evidence/events.txt'),
    ],
    docs=["https://kubernetes.io/docs/concepts/cluster-administration/logging/", "https://kubernetes.io/docs/tasks/debug/debug-cluster/resource-metrics-pipeline/"])

# ---------------------------------------------------------------- INTERMEDIATE
lab(n="06", lvl=2, slug="config-secrets-rollouts", title="ConfigMaps, Secrets, commands and rolling updates", dom="Workloads & Scheduling (15 %)", mins=50,
    why="Real apps need configuration, secrets and zero-downtime releases.",
    scenario="Release a configurable app in `lab-06` and control how it rolls out.",
    tasks=[
      "Create ConfigMap `app-config` with `APP_COLOR=blue` and `APP_MODE=prod`.",
      "Create Secret `db-secret` with `DB_USER=app` and `DB_PASSWORD=S3cr3t!`.",
      "Create Deployment `app` (busybox:1.36, 2 replicas) that runs `sh -c 'env; sleep 3600'`, loads all keys from `app-config` with envFrom, and gets `DB_PASSWORD` from the Secret as env var `PASSWORD`.",
      "Mount `app-config` as files at `/etc/app` in the same Deployment.",
      "Set the rollout strategy of `app` to RollingUpdate with maxSurge 1 and maxUnavailable 0.",
      "Change `APP_COLOR` to `green` and restart the Deployment so the pods pick it up. Record the steps in the README.",
    ],
    setup="""
reset_ns lab-06
info "lab-06 is ready"
""",
    checks=[
      ("app-config has APP_COLOR=green and APP_MODE=prod", '[ "$(jp -n lab-06 cm app-config "{.data.APP_COLOR} {.data.APP_MODE}")" = "green prod" ]'),
      ("db-secret has DB_PASSWORD", '[ "$(jp -n lab-06 secret db-secret "{.data.DB_PASSWORD}" | base64 -d)" = "S3cr3t!" ]'),
      ("app uses envFrom app-config", '[ "$(jp -n lab-06 deploy app "{.spec.template.spec.containers[0].envFrom[0].configMapRef.name}")" = "app-config" ]'),
      ("PASSWORD comes from db-secret", 'kubectl -n lab-06 get deploy app -o json | grep -q secretKeyRef'),
      ("app-config mounted at /etc/app", '[ "$(jp -n lab-06 deploy app "{.spec.template.spec.containers[0].volumeMounts[0].mountPath}")" = "/etc/app" ]'),
      ("maxSurge 1 / maxUnavailable 0", '[ "$(jp -n lab-06 deploy app "{.spec.strategy.rollingUpdate.maxSurge} {.spec.strategy.rollingUpdate.maxUnavailable}")" = "1 0" ]'),
      ("Running pods see APP_COLOR=green", 'p=$(kubectl -n lab-06 get pods -l app=app -o name | head -1); kubectl -n lab-06 exec "$p" -- env | grep -q APP_COLOR=green'),
    ],
    docs=["https://kubernetes.io/docs/concepts/configuration/configmap/", "https://kubernetes.io/docs/concepts/configuration/secret/", "https://kubernetes.io/docs/concepts/workloads/controllers/deployment/#rolling-update-deployment"])

lab(n="07", lvl=2, slug="multi-container-autoscaling", title="Multi-container pods, init containers and autoscaling", dom="Workloads & Scheduling (15 %)", mins=45,
    why="Sidecars and init containers are standard patterns, and HPA is how apps handle load.",
    scenario="Build a pod with a sidecar that ships logs, an init step, and an autoscaled Deployment in `lab-07`.",
    tasks=[
      "Create pod `logger` with container `app` (busybox:1.36) that appends the date to `/var/log/app.log` every 5 s, and a native sidecar `shipper` (initContainer with `restartPolicy: Always`) that runs `tail -F /var/log/app.log`. They share an emptyDir.",
      "Create pod `waiter` (nginx:1.27) with an init container `wait-for-db` that waits until the Service `db` in `lab-07` resolves in DNS. Then create Service `db` and watch the pod start.",
      "Create Deployment `api` (registry.k8s.io/hpa-example, 1 replica, request cpu 200m) and a Service `api` on port 80.",
      "Create an HPA for `api`: 1 to 5 replicas, 50 % CPU. Generate load and save `kubectl get hpa -w` output to `lab-07/evidence/hpa.txt`.",
    ],
    setup="""
reset_ns lab-07
info "lab-07 is ready"
""",
    checks=[
      ("logger has a native sidecar shipper", '[ "$(jp -n lab-07 pod logger "{.spec.initContainers[?(@.name==\\"shipper\\")].restartPolicy}")" = "Always" ]'),
      ("logger shares an emptyDir", 'kubectl -n lab-07 get pod logger -o json | grep -q emptyDir'),
      ("shipper sees log lines", 'kubectl -n lab-07 logs logger -c shipper --tail=1 | grep -q .'),
      ("waiter has init container wait-for-db and is Ready", '[ "$(jp -n lab-07 pod waiter "{.spec.initContainers[0].name}")" = "wait-for-db" ] && ready -n lab-07 waiter'),
      ("api requests 200m CPU", '[ "$(jp -n lab-07 deploy api "{.spec.template.spec.containers[0].resources.requests.cpu}")" = "200m" ]'),
      ("HPA api 1..5 at 50 %", '[ "$(jp -n lab-07 hpa api "{.spec.minReplicas} {.spec.maxReplicas} {.spec.metrics[0].resource.target.averageUtilization}")" = "1 5 50" ]'),
      ("HPA evidence saved", '[ -s labs/2-intermediate/07-multi-container-autoscaling/evidence/hpa.txt ]'),
    ],
    docs=["https://kubernetes.io/docs/concepts/workloads/pods/sidecar-containers/", "https://kubernetes.io/docs/concepts/workloads/pods/init-containers/", "https://kubernetes.io/docs/tasks/run-application/horizontal-pod-autoscale-walkthrough/"])

lab(n="08", lvl=2, slug="rbac-serviceaccounts", title="RBAC, ServiceAccounts and users", dom="Cluster Architecture (25 %)", mins=50,
    why="Least privilege is the first thing a security review checks. RBAC is on every CKA exam.",
    scenario="Give a developer, a CI pipeline and an auditor exactly the rights they need.",
    tasks=[
      "Create Role `developer` in `lab-08` that can get, list, create and delete pods and deployments, and bind it to user `dev-anna`.",
      "Create ServiceAccount `ci` in `lab-08` and give it rights to update deployments in `lab-08` only (Role `deployer`, RoleBinding `ci-deployer`).",
      "Create ClusterRole `node-reader` (get, list, watch nodes) and bind it to group `auditors`.",
      "Create a user certificate for `dev-anna` with a CertificateSigningRequest named `dev-anna`, approve it, and add a kubeconfig context `anna` that uses it. Save `kubectl --context anna auth can-i --list -n lab-08` to `lab-08/evidence/anna.txt`.",
      "Prove with `kubectl auth can-i` that `dev-anna` can NOT delete secrets in `lab-08`.",
    ],
    setup="""
reset_ns lab-08
kubectl delete clusterrole node-reader --ignore-not-found >/dev/null
kubectl delete clusterrolebinding node-reader --ignore-not-found >/dev/null
info "lab-08 is ready"
""",
    checks=[
      ("dev-anna can create deployments in lab-08", '[ "$(kubectl auth can-i create deployments -n lab-08 --as dev-anna)" = yes ]'),
      ("dev-anna can delete pods in lab-08", '[ "$(kubectl auth can-i delete pods -n lab-08 --as dev-anna)" = yes ]'),
      ("dev-anna can NOT delete secrets", '[ "$(kubectl auth can-i delete secrets -n lab-08 --as dev-anna)" = no ]'),
      ("ci can update deployments in lab-08", '[ "$(kubectl auth can-i update deployments -n lab-08 --as system:serviceaccount:lab-08:ci)" = yes ]'),
      ("ci can NOT update deployments in default", '[ "$(kubectl auth can-i update deployments -n default --as system:serviceaccount:lab-08:ci)" = no ]'),
      ("group auditors can list nodes", '[ "$(kubectl auth can-i list nodes --as someone --as-group auditors)" = yes ]'),
      ("CSR for dev-anna approved", '[ "$(jp csr dev-anna "{.status.conditions[0].type}")" = Approved ]'),
      ("anna.txt evidence saved", '[ -s labs/2-intermediate/08-rbac-serviceaccounts/evidence/anna.txt ]'),
    ],
    docs=["https://kubernetes.io/docs/reference/access-authn-authz/rbac/", "https://kubernetes.io/docs/reference/access-authn-authz/certificate-signing-requests/"])

lab(n="09", lvl=2, slug="security-context-network-policy", title="Security contexts and NetworkPolicies", dom="Services & Networking (20 %)", mins=50,
    why="Containers should not run as root, and pods should only talk to what they need.",
    scenario="A three-tier app (frontend, api, db) runs in `lab-09` with no restrictions. Lock it down.",
    tasks=[
      "Create pod `secure` (busybox:1.36, `sleep 3600`) that runs as user 1000, group 3000, with a read-only root filesystem, no privilege escalation and all capabilities dropped.",
      "Apply a default-deny ingress policy `default-deny` in `lab-09`.",
      "Allow `frontend` -> `api` on TCP 8080 and `api` -> `db` on TCP 5432 only (policies `allow-frontend-api` and `allow-api-db`).",
      "Prove it: frontend can reach api, frontend can NOT reach db. Save the commands and output to `lab-09/evidence/connectivity.txt`.",
    ],
    setup="""
reset_ns lab-09
for t in frontend:80 api:8080 db:5432; do
  n=${t%%:*}; p=${t##*:}
  kubectl -n lab-09 run "$n" --image=registry.k8s.io/e2e-test-images/agnhost:2.53 --labels="tier=$n" --port="$p" -- /agnhost netexec --http-port="$p" >/dev/null
  kubectl -n lab-09 expose pod "$n" --port="$p" >/dev/null
done
info "lab-09 is ready. Note: kind's default CNI (kindnet) enforces NetworkPolicy from kind v0.24."
""",
    checks=[
      ("secure runs as 1000 with readOnlyRootFilesystem", '[ "$(jp -n lab-09 pod secure "{.spec.securityContext.runAsUser}{.spec.containers[0].securityContext.runAsUser} {.spec.containers[0].securityContext.readOnlyRootFilesystem}")" = "1000 true" ]'),
      ("secure drops ALL capabilities", 'kubectl -n lab-09 get pod secure -o json | grep -A2 drop | grep -q ALL'),
      ("default-deny selects all pods", '[ "$(jp -n lab-09 netpol default-deny "{.spec.podSelector}")" = "{}" ]'),
      ("frontend reaches api", 'kubectl -n lab-09 exec frontend -- /agnhost connect api:8080 --timeout=3s'),
      ("frontend can NOT reach db", '! kubectl -n lab-09 exec frontend -- /agnhost connect db:5432 --timeout=3s'),
      ("api reaches db", 'kubectl -n lab-09 exec api -- /agnhost connect db:5432 --timeout=3s'),
      ("Connectivity evidence saved", '[ -s labs/2-intermediate/09-security-context-network-policy/evidence/connectivity.txt ]'),
    ],
    docs=["https://kubernetes.io/docs/tasks/configure-pod-container/security-context/", "https://kubernetes.io/docs/concepts/services-networking/network-policies/"])

lab(n="10", lvl=2, slug="storage", title="PersistentVolumes, claims and StorageClasses", dom="Storage (10 %)", mins=45,
    why="Databases and queues need data that survives a pod restart.",
    scenario="Give an app in `lab-10` persistent storage, both static and dynamic.",
    tasks=[
      "Create PV `pv-log` (100Mi, ReadWriteOnce, hostPath `/tmp/pv-log`, Retain, storageClassName `manual`).",
      "Create PVC `claim-log` (50Mi, RWO, storageClassName `manual`) in `lab-10` and confirm it binds to `pv-log`.",
      "Create pod `writer` (busybox:1.36) that mounts `claim-log` at `/data` and writes a file. Delete and recreate the pod and show the file is still there.",
      "Create StorageClass `fast` (provisioner `rancher.io/local-path`, WaitForFirstConsumer, allowVolumeExpansion true) and a PVC `dyn` (1Gi) using it plus a pod that uses `dyn`.",
      "Explain in the README what happens to `pv-log` when `claim-log` is deleted, and why.",
    ],
    setup="""
reset_ns lab-10
kubectl delete pv pv-log --ignore-not-found >/dev/null
kubectl delete sc fast --ignore-not-found >/dev/null
info "lab-10 is ready"
""",
    checks=[
      ("pv-log is Retain / manual", '[ "$(jp pv pv-log "{.spec.persistentVolumeReclaimPolicy} {.spec.storageClassName}")" = "Retain manual" ]'),
      ("claim-log is Bound to pv-log", '[ "$(jp -n lab-10 pvc claim-log "{.status.phase} {.spec.volumeName}")" = "Bound pv-log" ]'),
      ("writer mounts claim-log at /data", '[ "$(jp -n lab-10 pod writer "{.spec.containers[0].volumeMounts[0].mountPath}")" = "/data" ]'),
      ("StorageClass fast is WaitForFirstConsumer", '[ "$(jp sc fast "{.volumeBindingMode} {.allowVolumeExpansion}")" = "WaitForFirstConsumer true" ]'),
      ("dyn is Bound", '[ "$(jp -n lab-10 pvc dyn "{.status.phase}")" = Bound ]'),
    ],
    docs=["https://kubernetes.io/docs/concepts/storage/persistent-volumes/", "https://kubernetes.io/docs/concepts/storage/storage-classes/"])

lab(n="11", lvl=2, slug="ingress-and-gateway-api", title="Ingress and Gateway API", dom="Services & Networking (20 %)", mins=60,
    why="Ingress routes HTTP traffic into the cluster. Gateway API is its successor and is part of the CKA curriculum since 2025.",
    scenario="Two apps (`shop`, `blog`) in `lab-11` need to be reachable on one address by path and host. Run `WITH_INGRESS=1 make cluster` first.",
    tasks=[
      "Create Ingress `apps` (class nginx): `/shop` -> `shop:80`, `/blog` -> `blog:80`, pathType Prefix.",
      "Test it from your machine with `curl localhost:8080/shop` and save the output to `lab-11/evidence/ingress.txt`.",
      "Install the Gateway API CRDs and an implementation of your choice (e.g. NGINX Gateway Fabric or Envoy Gateway). Document what you installed and why.",
      "Create a Gateway `web` and an HTTPRoute `apps-route` that routes host `shop.local` to `shop` and `blog.local` to `blog`.",
      "Migrate the Ingress rules to the HTTPRoute and explain the differences in the README.",
    ],
    setup="""
reset_ns lab-11
for a in shop blog; do
  kubectl -n lab-11 create deployment "$a" --image=registry.k8s.io/e2e-test-images/agnhost:2.53 -- /agnhost netexec --http-port=80 >/dev/null
  kubectl -n lab-11 expose deployment "$a" --port=80 >/dev/null
done
info "lab-11 is ready"
""",
    checks=[
      ("Ingress apps uses class nginx", '[ "$(jp -n lab-11 ingress apps "{.spec.ingressClassName}")" = nginx ]'),
      ("Ingress routes /shop and /blog", 'kubectl -n lab-11 get ingress apps -o json | grep -q "/shop" && kubectl -n lab-11 get ingress apps -o json | grep -q "/blog"'),
      ("Gateway API CRDs installed", 'kubectl get crd httproutes.gateway.networking.k8s.io'),
      ("HTTPRoute apps-route has both hosts", 'kubectl -n lab-11 get httproute apps-route -o json | grep -q shop.local && kubectl -n lab-11 get httproute apps-route -o json | grep -q blog.local'),
      ("Ingress evidence saved", '[ -s labs/2-intermediate/11-ingress-and-gateway-api/evidence/ingress.txt ]'),
    ],
    docs=["https://kubernetes.io/docs/concepts/services-networking/ingress/", "https://gateway-api.sigs.k8s.io/guides/", "https://kubernetes.io/docs/concepts/services-networking/gateway/"])

lab(n="12", lvl=2, slug="helm-and-kustomize", title="Helm and Kustomize", dom="Cluster Architecture (25 %)", mins=45,
    why="Nobody deploys real systems with loose YAML. Helm and Kustomize are how manifests are packaged and varied per environment.",
    scenario="Package an app for dev and prod with Kustomize, and manage a third-party chart with Helm.",
    tasks=[
      "Write a Kustomize base in `manifests/base` (Deployment + Service for nginx:1.27).",
      "Create overlays `dev` (1 replica, namespace `lab-12-dev`) and `prod` (3 replicas, namespace `lab-12-prod`, label `env=prod`, a resource limit patch).",
      "Apply both overlays with `kubectl apply -k`.",
      "Install the bitnami/nginx chart (or another chart) as release `web` in `lab-12-helm` with replicaCount 2, upgrade it to 3, then roll back. Save `helm history web -n lab-12-helm` to `lab-12/evidence/helm.txt`.",
    ],
    setup="""
kubectl delete ns lab-12-dev lab-12-prod lab-12-helm --ignore-not-found >/dev/null
info "lab-12 is ready"
""",
    checks=[
      ("dev overlay: 1 replica", '[ "$(jp -n lab-12-dev deploy -l app=web "{.items[0].spec.replicas}")" = 1 ]'),
      ("prod overlay: 3 replicas with env=prod", '[ "$(jp -n lab-12-prod deploy -l env=prod "{.items[0].spec.replicas}")" = 3 ]'),
      ("Helm release web exists", 'helm status web -n lab-12-helm'),
      ("Helm history has a rollback", 'helm history web -n lab-12-helm | grep -qi rollback'),
    ],
    docs=["https://kubernetes.io/docs/tasks/manage-kubernetes-objects/kustomization/", "https://helm.sh/docs/intro/using_helm/"])

# ---------------------------------------------------------------- ADVANCED
lab(n="13", lvl=3, slug="cluster-maintenance", title="Node maintenance: drain, cordon and PodDisruptionBudgets", dom="Cluster Architecture (25 %)", mins=40,
    why="Nodes get patched and replaced all the time. Doing it without downtime is a core admin skill.",
    scenario="Patch worker 1 without taking the app in `lab-13` down.",
    tasks=[
      "Create a PodDisruptionBudget `web-pdb` for Deployment `web` (minAvailable 2).",
      "Drain `cka-worker` (ignore DaemonSets) and watch the PDB keep the app available. Save the drain output to `lab-13/evidence/drain.txt`.",
      "Explain why `orphan` blocks the drain and how you handled it.",
      "Uncordon the node and rebalance `web` with a rollout restart.",
      "Cordon `cka-worker2` and confirm that new pods avoid it. Then uncordon it.",
    ],
    setup="""
reset_ns lab-13
kubectl uncordon "$W1" "$W2" >/dev/null 2>&1 || true
kubectl -n lab-13 create deployment web --image=nginx:1.27 --replicas=3 >/dev/null
kubectl -n lab-13 run orphan --image=nginx:1.27 --overrides="{\\"spec\\":{\\"nodeName\\":\\"$W1\\"}}" >/dev/null
info "lab-13 is ready"
""",
    checks=[
      ("web-pdb minAvailable 2", '[ "$(jp -n lab-13 pdb web-pdb "{.spec.minAvailable}")" = 2 ]'),
      ("drain evidence saved", 'grep -qi drained labs/3-advanced/13-cluster-maintenance/evidence/drain.txt'),
      ("both workers schedulable again", '[ -z "$(jp node "$W1" "{.spec.unschedulable}")$(jp node "$W2" "{.spec.unschedulable}")" ]'),
      ("web has 3 ready replicas", '[ "$(jp -n lab-13 deploy web "{.status.readyReplicas}")" = 3 ]'),
    ],
    docs=["https://kubernetes.io/docs/tasks/administer-cluster/safely-drain-node/", "https://kubernetes.io/docs/tasks/run-application/configure-pdb/"])

lab(n="14", lvl=3, slug="etcd-backup-restore", title="etcd backup and restore", dom="Cluster Architecture (25 %)", mins=60,
    why="etcd holds the whole cluster state. A backup you have never restored is not a backup.",
    scenario="Take a snapshot, break things, restore, and prove the data came back.",
    tasks=[
      "Create namespace `lab-14` with ConfigMap `before-backup`.",
      "Take an etcd snapshot with etcdctl (find the endpoint and certificate paths in the etcd static pod manifest). Save it as `/var/lib/etcd-backup/snap.db` on the control plane node.",
      "Verify the snapshot with `etcdutl snapshot status` and save the output to `lab-14/evidence/snapshot-status.txt`.",
      "Create ConfigMap `after-backup`, then restore the snapshot to `/var/lib/etcd-restore` and point the etcd static pod at the new data dir.",
      "Prove it: `before-backup` exists and `after-backup` does not. Write the full runbook in the README.",
    ],
    setup="""
kubectl delete ns lab-14 --ignore-not-found >/dev/null
info "lab-14 is ready. Hint: kubectl -n kube-system get pod etcd-$CP -o yaml | grep -e cert -e key -e listen-client"
""",
    checks=[
      ("before-backup exists after restore", 'kubectl -n lab-14 get cm before-backup'),
      ("after-backup is gone after restore", '! kubectl -n lab-14 get cm after-backup'),
      ("snapshot status evidence saved", '[ -s labs/3-advanced/14-etcd-backup-restore/evidence/snapshot-status.txt ]'),
    ],
    docs=["https://kubernetes.io/docs/tasks/administer-cluster/configure-upgrade-etcd/#backing-up-an-etcd-cluster", "https://etcd.io/docs/latest/op-guide/recovery/"])

lab(n="15", lvl=3, slug="kubeadm-install-upgrade", title="Install and upgrade a cluster with kubeadm", dom="Cluster Architecture (25 %)", mins=180,
    why="kind hides the installation. The exam and real on-prem work do not. This lab is done on real VMs.",
    scenario="Build a 1 + 1 node cluster with kubeadm on two VMs (Multipass, Vagrant, a cloud provider or killercoda.com), then upgrade it one minor version. kind cannot do this, so the proof is a terminal log and screenshots in `evidence/`.",
    tasks=[
      "Prepare both nodes: containerd, kernel modules, sysctl, swap off, kubeadm/kubelet/kubectl from pkgs.k8s.io.",
      "`kubeadm init` on the control plane with a pod CIDR, install a CNI (Calico or Cilium), and `kubeadm join` the worker.",
      "Upgrade the control plane one minor version: kubeadm, `kubeadm upgrade plan/apply`, drain, kubelet + kubectl, restart kubelet, uncordon.",
      "Upgrade the worker with `kubeadm upgrade node`.",
      "Check certificate expiry with `kubeadm certs check-expiration` and save it to evidence.",
      "Write the full runbook in the README, including every error you hit and how you fixed it.",
    ],
    setup="""
info "This lab runs on real VMs, not on kind. Follow the README and save your terminal logs in evidence/."
""",
    checks=[
      ("Runbook evidence exists", '[ -n "$(ls labs/3-advanced/15-kubeadm-install-upgrade/evidence/ 2>/dev/null)" ]'),
    ],
    docs=["https://kubernetes.io/docs/setup/production-environment/tools/kubeadm/create-cluster-kubeadm/", "https://kubernetes.io/docs/tasks/administer-cluster/kubeadm/kubeadm-upgrade/"])

lab(n="16", lvl=3, slug="troubleshooting", title="Troubleshooting: break and fix", dom="Troubleshooting (30 %)", mins=90,
    why="30 % of the exam and most of the real job. The skill is a calm method, not memorised fixes.",
    scenario="`setup.sh` breaks things on purpose. Fix each one using the method: observe, read events/logs, form a hypothesis, change one thing, verify. Write down each incident like a short postmortem in the README.",
    tasks=[
      "Incident 1: Deployment `checkout` in `lab-16` never becomes ready.",
      "Incident 2: Service `orders` answers with connection refused.",
      "Incident 3: Pod `reports` is stuck in Pending.",
      "Incident 4: Deployment `cache` restarts over and over (CrashLoopBackOff).",
      "Incident 5 (control plane): run `make break-scheduler`, then find out why new pods stay Pending and fix the scheduler manifest.",
      "For each incident write: symptom, commands used, root cause, fix, how to prevent it.",
    ],
    setup="""
reset_ns lab-16
kubectl -n lab-16 create deployment checkout --image=nginx:1.27 >/dev/null
kubectl -n lab-16 patch deploy checkout --type=json -p='[{"op":"add","path":"/spec/template/spec/containers/0/readinessProbe","value":{"httpGet":{"path":"/","port":8081},"periodSeconds":3}}]' >/dev/null
kubectl -n lab-16 create deployment orders --image=nginx:1.27 >/dev/null
kubectl -n lab-16 create service clusterip orders --tcp=80:8080 >/dev/null
kubectl -n lab-16 run reports --image=nginx:1.27 --overrides='{"spec":{"nodeSelector":{"disk":"nvme"}}}' >/dev/null
kubectl -n lab-16 create deployment cache --image=redis:7 >/dev/null
kubectl -n lab-16 patch deploy cache --type=json -p='[{"op":"add","path":"/spec/template/spec/containers/0/command","value":["redis-server","--maxmemory","lots"]}]' >/dev/null
info "Incidents created in lab-16. Good luck."
""",
    checks=[
      ("checkout is ready", '[ "$(jp -n lab-16 deploy checkout "{.status.readyReplicas}")" = 1 ]'),
      ("orders targets port 80", '[ "$(jp -n lab-16 svc orders "{.spec.ports[0].targetPort}")" = 80 ]'),
      ("reports is Running", '[ "$(jp -n lab-16 pod reports "{.status.phase}")" = Running ]'),
      ("cache is ready", '[ "$(jp -n lab-16 deploy cache "{.status.readyReplicas}")" = 1 ]'),
      ("scheduler is running", 'kubectl -n kube-system get pod "kube-scheduler-$CP" -o jsonpath="{.status.phase}" | grep -q Running'),
    ],
    docs=["https://kubernetes.io/docs/tasks/debug/debug-application/", "https://kubernetes.io/docs/tasks/debug/debug-cluster/"])

# ----------------------------------------------------------------- render
README = """# Lab {n} · {title}

<!-- Status is updated by me when the lab is done. Only labs marked ✅ are in completed.txt and tested by CI. -->
**Level:** {level} · **CKA domain:** {dom} · **Time box:** ~{mins} min · **Status:** ⏳ Planned

## Why this matters
{why}

## Scenario
{scenario}

## Tasks
{tasks}

## How to run
```bash
make lab L={n}        # build the starting state
# ...solve the tasks...
make verify L={n}     # automatic checks against the live cluster
```

My solution lives in [`manifests/`](manifests/) (declarative) and [`solve.sh`](solve.sh) (imperative steps), so
`make solve L={n}` rebuilds it from scratch. Evidence (command output, screenshots) is in [`evidence/`](evidence/).

## How I solved it
<!-- The commands I ran, in order, with a one-line explanation each. Keep it honest: include the dead ends. -->

## What I learned
<!-- 3–5 bullets. What surprised me, what I will do differently next time. -->

## Problems I hit
| Symptom | Root cause | Fix |
|---|---|---|
|  |  |  |

## Exam notes
<!-- Fastest imperative commands, docs page I used, time it took me. -->

## References
{docs}
"""

def render(l):
    lvl = l["lvl"]
    d = os.path.join(ROOT, "labs", LEVEL[lvl], f'{l["n"]}-{l["slug"]}')
    os.makedirs(os.path.join(d, "manifests"), exist_ok=True)
    os.makedirs(os.path.join(d, "evidence"), exist_ok=True)
    rp = os.path.join(d, "README.md")
    if os.path.exists(rp) and "<!-- mine -->" in open(rp).read():
        print("skip (has my notes)", d); return
    tasks = "\n".join(f"{i+1}. {t}" for i, t in enumerate(l["tasks"]))
    docs = "\n".join(f"- {u}" for u in l["docs"])
    open(rp, "w").write(README.format(level=LVL_NAME[lvl], tasks=tasks, docs=docs, **{k: l[k] for k in ("n", "title", "dom", "mins", "why", "scenario")}))
    lib = '"$(dirname "$0")/../../../scripts/lib.sh"'
    open(os.path.join(d, "setup.sh"), "w").write(f'#!/usr/bin/env bash\n# Builds the starting state for lab {l["n"]}. Safe to run again: it resets the lab.\nsource {lib}\n' + textwrap.dedent(l["setup"]).strip() + "\n")
    v = [f'#!/usr/bin/env bash\n# Checks the live cluster against the tasks in README.md.\nsource {lib}\ncd "$(dirname "$0")/../../.." || exit 1\ntitle "Lab {l["n"]} · {l["title"]}"']
    for desc, test in l["checks"]:
        v.append(f"check {json.dumps(desc)} {sh_quote(test)}")
    v.append("summary")
    open(os.path.join(d, "verify.sh"), "w").write("\n".join(v) + "\n")
    for f in ("setup.sh", "verify.sh"): os.chmod(os.path.join(d, f), 0o755)
    for k in ("manifests", "evidence"):
        g = os.path.join(d, k, ".gitkeep")
        if not os.listdir(os.path.join(d, k)): open(g, "w").close()

def sh_quote(s):
    return "'" + s.replace("'", "'\"'\"'") + "'"

if __name__ == "__main__":
    for l in LABS: render(l)
    json.dump([{k: l[k] for k in ("n", "lvl", "slug", "title", "dom", "mins")} for l in LABS], open(os.path.join(ROOT, "tools", "labs.json"), "w"), indent=1, ensure_ascii=False)
    print(len(LABS), "labs")
