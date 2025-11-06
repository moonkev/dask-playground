from dask_kubernetes import KubeCluster, make_pod_spec
from dask.distributed import Client

# Define a simple pod spec for Dask workers
pod_spec = make_pod_spec(
    image="daskdev/dask:latest",
    memory_limit="2G",
    memory_request="2G",
    cpu_limit=1,
    cpu_request=1,
)

# Create a Dask cluster on Kubernetes
cluster = KubeCluster(pod_spec)
cluster.scale(2)  # scale to 2 workers

# Connect a Dask client
client = Client(cluster)

# Example computation
future = client.submit(lambda x: x + 1, 10)
result = future.result()
print(f"Result from Dask cluster: {result}")

# Optionally, close the client and cluster
client.close()
cluster.close()
