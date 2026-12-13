import asyncio

async def main():
    await tarefa(1,4)
    await tarefa(2,6)

async def tarefa(nome,duracao):
    print(f"Iniciando a tarefa {nome} com duração de {duracao} segundos")
    await asyncio.sleep(duracao)
    print(f"Tarefa {nome} concluída")

if __name__== "__main__":
    asyncio.run(main())
