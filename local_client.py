from dask.distributed import Client


if __name__ == "__main__":
    import asyncio
    from dask.distributed import Client

    async def main():
        client = await Client(asynchronous=True)
        future = client.submit(lambda x: x + 1, 10)
        result = await future
        print(f"Result: {result}")
        await client.close()
        return result

    asyncio.run(main())