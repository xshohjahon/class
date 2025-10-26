class Kutubxona:
    def __init__(self,nom,kitoblar_soni):
        self.nom=nom
        self.kitob=kitoblar_soni
    def malumot(self):
        print(f'{self.nom} da {self.kitob} shuncha kitob bor')

ibrat=Kutubxona('Ibrat',5000)
ibrat.malumot()
