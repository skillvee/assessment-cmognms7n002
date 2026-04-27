export default function Home() {
  return (
    <main className="flex min-h-screen flex-col items-center justify-between p-24">
      <div className="z-10 w-full max-w-5xl items-center justify-between font-mono text-sm lg:flex">
        <h1 className="text-4xl font-bold">QAgent Dashboard</h1>
        <p>El backend de Chainlit está corriendo en el puerto 8000.</p>
      </div>
    </main>
  )
}