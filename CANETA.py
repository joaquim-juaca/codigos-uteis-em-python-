#cor
#tampa
#carga                        
#ponta                        

class Caneta:   
    def __init__(self, cor: str, tampar: bool, carga: int, ponta: float):
        self.cor=cor
        self.tampa=tampar
        self.carga=carga
        self.ponta=ponta
        
    def cor_preta(self):
        self.cor = "preta"
    
    def cor_azul(self):
        self.cor = "azul"
        
    def cor_verde(self):
        self.cor = "verde"
                
    def cor_vermelho(self):
        self.cor = "vermelho"  
    
    def tampar(self):
        self.tampar = True
    
    def destampar(self):
        self.tampar = False
    
    def carga(self):
        self.carga = 100
    
    def carga(self):
        self.carga = 0   
        
    def ponta_grossa(self):
        self.ponta = 2.0
    
    def ponta_media(self):
        self.ponta = 0.9
        
    def ponta_fina(self):
        self.ponta = 0.7
        
    def escrever(self, texto: str):
        if self.tampar:
            print("erro: a caneta está tempada!")
            return 
        if self.carga <= 0:
            print("erro: caneta está sem carga!")
            return
        if self.cor_azul:
            print("caneta  terá a cor azul")
        if self.cor_preta:
            print("caneta  terá a cor preta")
        if self.cor_verde:
            print("caneta  terá a cor verde")
        if self.cor_vermelho:
            print("caneta  terá a cor vermelha") 
        if self.ponta_fina:
            print("sua ponta será 0.7")
        if self.ponta_media:
            print("sua ponta será 0.9")
        if self.ponta_grossa:
            print("sua ponta será 2.0")


        




            
        
            

          
        
        
        
        
