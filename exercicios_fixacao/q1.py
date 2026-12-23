
ocorrencias = {(1,(1,0,2)):2,(1,(1,2,1)):1,(3,(1,0,0)):2}


def registrar_configuracao(ocorrencias,servidor,estado_geral):
    
    ocorrencia = (servidor,estado_geral)
    
    if ocorrencias.get(ocorrencia,0) == 0:
        ocorrencias[ocorrencia] = 1
        return False
    
    else:
        ocorrencias[ocorrencia] +=1
        if ocorrencias[ocorrencia] >=3:
            return True            
        return False
    
def simular(ocorrencias,servidor,estado_geral):
    copia_ocorrencias = ocorrencias.copy()
    
    registrar_configuracao(copia_ocorrencias,servidor,estado_geral)
    
    return copia_ocorrencias
    


def testar(ocorrencias):
    
    resultado = []
    
    if registrar_configuracao(ocorrencias,1,(1,0,2)):
        resultado.append("Passou")
    else:
            resultado.append("Reprovou")
    
    if not registrar_configuracao(ocorrencias,2,(0,1,1)):
        resultado.append("Passou")
    else:
            resultado.append("Reprovou")
            
    dic=simular(ocorrencias,3,(0,1,2))
    dic_original = ocorrencias.get((3,(0,1,2)),0)
    if dic[(3,(0,1,2))] == 1 and dic_original == 0:
        resultado.append("Passou")
    else:
        resultado.append("Reprovou")
        
        
        
    
    
    registrar_configuracao(ocorrencias,1,(1,0,0))
    antes = ocorrencias[(3,(1,0,0))]    
    depois = ocorrencias[(1,(1,0,0))]
    
    if antes ==2 and depois ==1:
        resultado.append("passou")
    else:
        resultado.append("Reprovou")    
        
    return resultado

print(testar(ocorrencias))