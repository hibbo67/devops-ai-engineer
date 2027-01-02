# Debugging checklist
1. kubectl get pods - status? Running, CrashLoopBackOff, CreateContainerConfigError, ImagePullBackOff
2. kubectl describe pod <name> - Events at bottom, exact error
3. kubectl logs <pod> --tail=50 - app diary
4. kubectl logs <pod> --previous - diary of crashed container
5. kubectl exec deployment/api -- env - check config inside
6. kubectl get events --sort-by=.lastTimestamp - building news

# Incident: Day 11 missing ConfigMap
Symptom: rollout stuck, new pod CreateContainerConfigError, old pods still Running.
Debug: kubectl describe pod, Events: configmap "api-config" not found.
Cause: configmap.yaml file was never saved, apply missed it.
Fix: recreate file, kubectl apply -f k8s/configmap.yaml, pod auto-recovered.
Lesson: verify file exists with ls before apply. Events tell exact error.
