import simpy
import random
import statistics

# Parametros
RANDOM_SEED = 42
RAM_CAPACITY = 100
CPU_INSTRUCTIONS = 3
NUM_CPUS = 1

random.seed(RANDOM_SEED)


# Proceso
def proceso(env, nombre, RAM, CPU, tiempos):

    tiempo_llegada = env.now

    memoria = random.randint(1, 10)
    instrucciones = random.randint(1, 10)

    # Solicitar RAM
    yield RAM.get(memoria)

    while instrucciones > 0:

        with CPU.request() as req:
            yield req

            ejecutar = min(CPU_INSTRUCTIONS, instrucciones)
            yield env.timeout(1)
            instrucciones -= ejecutar

        if instrucciones <= 0:
            break

        # Decidir si va a waiting
        decision = random.randint(1, 21)

        if decision == 1:
            yield env.timeout(1)

    # Terminado
    yield RAM.put(memoria)

    tiempo_total = env.now - tiempo_llegada
    tiempos.append(tiempo_total)


# Generador de procesos
def generador_procesos(env, RAM, CPU, total_procesos, interval, tiempos):

    for i in range(total_procesos):

        env.process(proceso(env, f"Proceso {i}", RAM, CPU, tiempos))

        tiempo_llegada = random.expovariate(1.0 / interval)
        yield env.timeout(tiempo_llegada)


# Ejecutar simulacion
def simulacion(num_procesos, interval, ram=RAM_CAPACITY, cpu_instr=CPU_INSTRUCTIONS, num_cpus=NUM_CPUS):

    env = simpy.Environment()

    RAM = simpy.Container(env, init=ram, capacity=ram)
    CPU = simpy.Resource(env, capacity=num_cpus)

    tiempos = []

    env.process(generador_procesos(env, RAM, CPU, num_procesos, interval, tiempos))

    env.run()

    promedio = statistics.mean(tiempos)
    desviacion = statistics.stdev(tiempos)

    return promedio, desviacion


procesos = [25, 50, 100, 150, 200]
intervalos = [10, 5, 1]


# ---- Tarea 1 y 2 ----
for interval in intervalos:
    print(f"Intervalo = {interval}")
    for p in procesos:
        random.seed(RANDOM_SEED)
        prom, dev = simulacion(p, interval)
        print(f"  Procesos: {p} | Promedio: {prom:.2f} | Desviacion: {dev:.2f}")
    print()


# ---- Tarea 3a: RAM = 200 ----
print("=== Tarea 3a: RAM = 200 ===")
for interval in intervalos:
    for p in procesos:
        random.seed(RANDOM_SEED)
        prom, dev = simulacion(p, interval, ram=200)
        print(f"  iv={interval} n={p} | Promedio: {prom:.2f} | Desviacion: {dev:.2f}")
print()


# ---- Tarea 3b: CPU rapido (6 instrucciones) ----
print("=== Tarea 3b: CPU rapido (6 instrucciones/turno) ===")
for interval in intervalos:
    for p in procesos:
        random.seed(RANDOM_SEED)
        prom, dev = simulacion(p, interval, cpu_instr=6)
        print(f"  iv={interval} n={p} | Promedio: {prom:.2f} | Desviacion: {dev:.2f}")
print()


# ---- Tarea 3c: 2 CPUs ----
print("=== Tarea 3c: 2 CPUs ===")
for interval in intervalos:
    for p in procesos:
        random.seed(RANDOM_SEED)
        prom, dev = simulacion(p, interval, num_cpus=2)
        print(f"  iv={interval} n={p} | Promedio: {prom:.2f} | Desviacion: {dev:.2f}")