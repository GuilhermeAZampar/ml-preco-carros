import { useState} from 'react'
import heroImg from './assets/hero.png'
import reactLogo from './assets/react.svg'
import viteLogo from './assets/vite.svg'
import './App.css'

function App() {
  const[marca,setMarca]=useState('')
  const[ano,setAno]=useState('')
  const[cambio,setCambio]=useState('')
  const[km_rodados,setKm]=useState('')
  const[combustivel,setCombustivel]=useState('')
  const[motor,setMotor]=useState('')
  const[preco,setPreco]=useState(null)
  const[erro,setErro]=useState('')
  const[carregando,setCarregando]=useState(false)

  async function buscar_preco(e){
    e.preventDefault()
    setCarregando(true)
    setErro('')
    fetch('http://127.0.0.1:8000/previsao',{
      method:"POST",
      headers:{
        'Content-type':'application/json'
      },
      body:JSON.stringify({"marca":marca,"ano":Number(ano),"cambio":cambio,"km_rodados":Number(km_rodados),"combustivel":combustivel,"motor":Number(motor)})
    })
        .then(async (response)=>{
            const data= await response.json()
            if(!response.ok){
              throw new Error(data.detail ||'Erro ao encontrar carro')
            }
            return data
        })
        .then(data=>{
          setPreco(data.preco_estimado)
        })
        .catch(error=>{
          setErro(error.message)
        })
        .finally(()=>{
          setCarregando(false)
        })
  }




  return (
    <>
      <div>
        <form onSubmit={buscar_preco}>
          <input type={"text"} placeholder={"Digite a marca do carro"} onChange={(e=>{setMarca(e.target.value)})}/>
          <input type={"number"} placeholder={"Digite o ano do carro"} onChange={(e=>{setAno(e.target.value)})}/>
          <input type={"text"} placeholder={"Digite o cambio do carro"} onChange={(e=>{setCambio(e.target.value)})}/>
          <input type={"number"} placeholder={"Digite quantos kms rodados o carro tem"} onChange={(e=>{setKm(e.target.value)})}/>
          <input type={"text"} placeholder={"Digite o tipo de combustivel do carro"} onChange={(e=>{setCombustivel(e.target.value)})}/>
          <input type={"text"} placeholder={"Digite o motor do carro (ex:1.0)"} onChange={(e=>{setMotor(e.target.value)})}/>
          <button type={"submit"}>{carregando ? 'Carregando...':'Enviar'}</button>
        </form>
        {erro &&(<p>{erro}</p>)}
        {preco !=null &&(
            <div className={"resultado"}>
              <span>Preço estimado</span>
              <strong>{preco.toLocaleString('pt-br',{style:"currency",currency:'BRL'})}</strong>
            </div>
        )}

      </div>


    </>
  )
}

export default App
