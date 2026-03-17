## Prerequisites

K8s cluster with cert manager:

```sh
kubectl apply -f https://github.com/cert-manager/cert-manager/releases/download/v1.20.0/cert-manager.yaml
```

Ollama with `gpt-oss:20b` model. (or just omit this step and let the agent fail, suffices for what we do here)

## Operator

Set up the OpenTelemetry operator:

```sh
kubectl apply -f https://github.com/open-telemetry/opentelemetry-operator/releases/latest/download/opentelemetry-operator.yaml
```

## Autoinstrumentation

We will need to build an extended autoinstrumentation image with additional dependencies. See [autoinstrumentation/requirements.txt](autoinstrumentation/requirements.txt) for details.

```sh
cd autoinstrumentation && docker build -t tomaspilar/trivia-autoinstrumentation .
```

Push to repository

```sh
docker push tomaspilar/trivia-autoinstrumentation
```

## Agent

Build the Trivia agent, local image suffices here

```sh
cd trivia_agent && docker build -t trivia-agent .
```

## Deploy

Deploy everything:

- Collector
- Instrumentation
- Agent
- ClickStack (Telemetry backend so we can see the results)

```sh
kubectl apply -k infra
```

## Port Forward services

Port forward the following services to probe the agent and look at the results:

- Agent - port 8000
- ClickStack UI - port 8080

## Test

Probe the agent:

```sh
cd client && uv run python client.py
```

Now look at http://localhost:8080
