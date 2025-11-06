from dask.distributed import Client, SSHCluster


if __name__ == "__main__":
    import asyncio
    from dask.distributed import Client


    async def main():
        cluster = await SSHCluster(
            ["localhost", "localhost"],
            connect_options={"known_hosts": None},
            worker_options={"nthreads": 1, "memory_limit": "1GB", "n_workers": 2},
            scheduler_options={"port": 0},
            asynchronous=True,
            remote_python="/home/moonkev/projects/dask-playground/.venv/bin/python",
        )

        client = await Client(cluster, asynchronous=True)
        future = client.submit(lambda x: x + 1, 10)
        print(f"Future: {future}")
        result = await future
        print(f"Result: {result}")
        await client.close()
        return result

    asyncio.run(main())
