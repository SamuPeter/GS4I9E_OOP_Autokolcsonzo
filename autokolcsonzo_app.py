from datetime import datetime
import re
from abc import ABC, abstractmethod

def valid_input(obj, attr, prompt):
    while True:
        value = input(prompt)
        try:
            setattr(obj, attr, value)
            return value
        except ValidationError as e:
            print(e)

def parse_date(s: str):
    try:
        return datetime.strptime(s, "%Y-%m-%d").date()
    except Exception:
        raise ValueError("Dátumot YYYY-MM-DD formátumban kell megadni")

class ValidationError(ValueError):
    pass

class Auto(ABC):
    def modify_auto(self):
        print(f"Jelenlegi adatok: {self}")
        uj_tipus = input(f"Új típus [{self.tipus}]: ").strip()
        if uj_tipus:
            self.tipus = uj_tipus
        uj_dij = input(f"Új bérleti díj [{self.berleti_dij}]: ").strip()
        if uj_dij:
            self.berleti_dij = float(uj_dij)
        uj_meghajtas = input(f"Új meghajtás (e/b/d) [{('e' if self.meghajtas else 'b/d')}]: ").strip().lower()
        if uj_meghajtas in ['e', 'b', 'd']:
            self.meghajtas = uj_meghajtas
        print("Autó módosítva.")
    # def __init__(self, rendszam: str=None, tipus: str=None, berleti_dij: float=None, meghajtas: str=None):
    #     if not rendszam or not isinstance(rendszam, str):
    #         raise ValidationError("A rendszámot meg kell adni")
    #     if not tipus or not isinstance(tipus, str):
    #         raise ValidationError("A típust meg kell adni")
    #     if not isinstance(berleti_dij, (int, float)) or berleti_dij <= 0:
    #         raise ValidationError("Bérleti díj pozitív lehet csak")
    #     if not isinstance(meghajtas, str) or meghajtas.lower() not in ['e', 'b', 'd']:
    #         raise ValidationError("Az mehajtást meg kell adni (e:elektromos, b:benzines, d:dízel)")
    #     self._rendszam = rendszam
    #     self._tipus = tipus
    #     self._berleti_dij = float(berleti_dij)
    #     self._meghajtas = meghajtas.lower() == 'e'
    def __init__(self):
        self._rendszam = None
        self._tipus = None
        self._berleti_dij = None
        self._meghajtas = None  

    @property
    def rendszam(self):
        return self._rendszam
    @rendszam.setter
    def rendszam(self, value):
        if not value or not isinstance(value, str):
            raise ValidationError(str(value) + " - Nem jó érték")
        pattern1 = r'^[a-zA-Z]{2,4}\d{3,6}$'
        if not (re.match(pattern1, value)):
            raise ValidationError(str(value) + " - Hibás rendszám formátum 2-4 betű és 3-6 számjegy kombinációja")
        self._rendszam = value

    @property
    def tipus(self):
        return self._tipus
    @tipus.setter
    def tipus(self, value):
        if not value or not isinstance(value, str):
            raise ValidationError(str(value) + " - Nem jó érték")
        self._tipus = value

    @property
    def berleti_dij(self):
        return self._berleti_dij
    @berleti_dij.setter
    def berleti_dij(self, value):
        try:
            ivalue = float(value)
        except Exception:
            raise ValidationError(str(value) + " - Nem szám")
        if ivalue <= 0:
            raise ValidationError(str(value) + " - Nem pozitív szám")
        self._berleti_dij = ivalue

    @property
    def meghajtas(self):
        return self._meghajtas
    @meghajtas.setter
    def meghajtas(self, value):
        if not isinstance(value, str) or value.lower() not in ['e', 'b', 'd']:
            raise ValidationError(str(value) + " - Nem jó érték")
        self._meghajtas = value.lower()

    @abstractmethod
    def __repr__(self):
        return f"Auto(rendszám={self._rendszam}, típus={self._tipus}, díj={self._berleti_dij})"


class Szemelyauto(Auto):
    def modify_auto(self):
        super().modify_auto()
        uj_valto = input(f"Új váltó [{self.valto}]: ").strip()
        if uj_valto:
            self.valto = uj_valto
        uj_csomagter = input(f"Új csomagtér (s/k/e) [{self.csomagter}]: ").strip().lower()
        if uj_csomagter in ['s', 'k', 'e']:
            self.csomagter = uj_csomagter
        uj_ferohely = input(f"Új férőhely [{self.ferohely}]: ").strip()
        if uj_ferohely:
            self.ferohely = int(uj_ferohely)
    # def __init__(self, rendszam: str=None, tipus: str=None, berleti_dij: float=None, valto: str=None, meghajtas: bool=None, csomagter: str=None, ferohely: int=None):
    #     super().__init__(rendszam, tipus, berleti_dij, meghajtas)
    #     if not isinstance(valto, str) or valto.lower() not in ['a', 'm']:
    #         raise ValidationError("A váltót meg kell adni")
    #     if not isinstance(csomagter, str) or csomagter.lower() not in ['s', 'k', 'e']:
    #         raise ValidationError("A csomagtér típusát meg kell adni (s: szedán, k: kombi, e: egyterű)")
    #     if not isinstance(ferohely, int) or ferohely <= 0:
    #         raise ValidationError("A férőhelyek számának pozitív egésznek kell lennie") 
    #     self._valto = valto
    #     self._meghajtas = meghajtas
    #     self._csomagter = csomagter
    #     self._ferohely = ferohely
    def __init__(self):
        super().__init__()

    @property
    def valto(self):
        return self._valto 
    @valto.setter
    def valto(self, value):
        if not isinstance(value, str) or value.lower() not in ['a', 'm']:
            raise ValidationError(str(value) + " - Nem jó érték")
        self._valto = value
    @property
    def csomagter(self):
        return self._csomagter
    @csomagter.setter
    def csomagter(self, value):
        if not isinstance(value, str) or value.lower() not in ['s', 'k', 'e']:
            raise ValidationError(str(value) + " - Nem jó érték")
        self._csomagter = value
    @property
    def ferohely(self):
        return self._ferohely
    @ferohely.setter
    def ferohely(self, value):      
        try:
            ivalue = int(value)
        except Exception:
            raise ValidationError(str(value) + " - Nem egész szám")
        if ivalue <= 0:
            raise ValidationError(str(value) + " - Nem pozitív egész szám")
        self._ferohely = ivalue
    def __repr__(self):
        return f"Személyauto({self._rendszam}, váltó={self._valto}, meghajtas={self._meghajtas}, csomagtér={self._csomagter}, férőhely={self._ferohely}, díj={self._berleti_dij})"

    # def from_auto(self, auto: Auto):
    #     self.rendszam = auto.rendszam
    #     self.tipus = auto.tipus
    #     self.berleti_dij = auto.berleti_dij
    #     self.meghajtas = auto.meghajtas


class Teherauto(Auto):
    def modify_auto(self):
        super().modify_auto()
        uj_teherbiras = input(f"Új teherbírás [{self.teherbiras}]: ").strip()
        if uj_teherbiras:
            self.teherbiras = int(uj_teherbiras)
    # def __init__(self, rendszam: str, tipus: str, berleti_dij: float, teherbiras: int, meghajtas: str):
    #     super().__init__(rendszam, tipus, berleti_dij, meghajtas)
    #     if not isinstance(teherbiras, int) or teherbiras <= 0:
    #         raise ValidationError("Teherbírásnak pozitív egész számnak kell lennie")
    #     self._teherbiras = teherbiras
    def __init__(self):
        super().__init__()

    @property
    def teherbiras(self):
        return self._teherbiras
    @teherbiras.setter
    def teherbiras(self, value):      
        try:
            ivalue = int(value)
        except Exception:
            raise ValidationError(str(value) + " - Nem egész szám")
        if ivalue <= 0:
            raise ValidationError(str(value) + " - Nem pozitív egész szám")
        self._teherbiras = ivalue

    def __repr__(self):
        return f"Teherauto({self._rendszam}, teherbírás={self._teherbiras}, meghajtás={self._meghajtas}, díj={self._berleti_dij})"

    # def from_auto(self, auto: Auto):
    #     self.rendszam = auto.rendszam
    #     self.tipus = auto.tipus
    #     self.berleti_dij = auto.berleti_dij
    #     self.meghajtas = auto.meghajtas


class Berles:
    def __init__(self, rendszam: str, kezdo_datum: str, szig: str):
        if not rendszam or not isinstance(rendszam, str):
            raise ValidationError("A rendszámot meg kell adni")
        self._rendszam = rendszam
        self._kezdo_datum = parse_date(kezdo_datum)
        self._szig = szig
        self._validate_szig()

    @property
    def rendszam(self):
        return self._rendszam

    @property
    def kezdo_datum(self):
        return self._kezdo_datum

    @property
    def szig(self):
        return self._szig

    def _validate_szig(self):
        s = self._szig
        if not isinstance(s, str) or len(s) != 8:
            raise ValidationError("A személyi igazolvány számnak 8 karakterből kell állnia: az első 6 számjegy, az utolsó 2 betű")
        first6 = s[:6]
        last2 = s[6:]
        if not first6.isdigit() or not last2.isalpha():
            raise ValidationError("A személyi igazolvány számnak az első 6 karakterének számjegyekből, az utolsó 2 karakterének betűkből kell állnia")

    def __repr__(self):
        return f"Bérlés(rendszám={self._rendszam}, dátum={self._kezdo_datum}, személyi igazolvány={self._szig})"


class Autokolcsonzo:
    def __init__(self, nev: str):
        if not nev or not isinstance(nev, str):
            raise ValidationError("A név megadása kötelező")
        self._nev = nev
        self._autok: List[Auto] = []
        self._berlesek: List[Berles] = []

    def add_auto(self, auto_obj: Auto) -> bool:
        if not isinstance(auto_obj, Auto):
            raise TypeError("Az auto_obj-nek Auto példánynak kell lennie")
        if any(a.rendszam == auto_obj.rendszam for a in self._autok):
            raise LookupError(f"Már létezik ilyen autó a rendszámmal {auto_obj.rendszam}")
        self._autok.append(auto_obj)
        return True

    def remove_auto(self, rendszam: str) -> bool:
        if not rendszam or not isinstance(rendszam, str):
            raise ValidationError("A rendszámot meg kell adni")
        if any(b.rendszam == rendszam for b in self._berlesek):
            raise LookupError("Nem lehet törölni olyan autót, amelynek aktív bérlései vannak")
        for i, a in enumerate(self._autok):
            if a.rendszam == rendszam:
                del self._autok[i]
                return True
        raise LookupError("Autó nem található")

    def modify_auto(self, rendszam: str) -> bool:
        if not rendszam or not isinstance(rendszam, str):
            raise ValidationError("A rendszámot meg kell adni")
        auto = self._find_auto(rendszam)
        if auto:
            auto.modify_auto()
            return True
        raise LookupError("Autó nem található")

    def list_autos(self):
        return list(self._autok)

    def _find_auto(self, rendszam: str):
        for a in self._autok:
            if a.rendszam == rendszam:
                return a
        return None

    def is_free(self, rendszam: str, datum_str: str) -> bool:
        d = parse_date(datum_str)
        for b in self._berlesek:
            if b.rendszam == rendszam and b.kezdo_datum == d:
                return False
        return True

    def rent_auto(self, rendszam: str, datum_str: str, szig: str) -> float:
        auto = self._find_auto(rendszam)
        if auto is None:
            raise LookupError("Autó nem található")
        if not self.is_free(rendszam, datum_str):
            raise LookupError("Az autó nem elérhető a kért dátumon")
        b = Berles(rendszam, datum_str, szig)
        self._berlesek.append(b)
        return auto.berleti_dij

    def cancel_rental(self, rendszam: str, kezdo_datum: str, szig: str) -> bool:
        d = parse_date(kezdo_datum)
        for i, b in enumerate(self._berlesek):
            if b.rendszam == rendszam and b.kezdo_datum == d and b.szig == szig:
                del self._berlesek[i]
                return True
        raise LookupError("Bérlés nem található")

    def list_rentals(self):
        return list(self._berlesek)


def preload(ac: Autokolcsonzo):
    # autók
    sz1 = Szemelyauto()
    sz1.rendszam = "ABC123"
    sz1.tipus = "Szemelyauto"
    sz1.berleti_dij = 15000
    sz1.valto = "a"
    sz1.meghajtas = "e"
    sz1.csomagter = "s"
    sz1.ferohely = 5
    ac.add_auto(sz1)
    
    sz2 = Szemelyauto()
    sz2.rendszam = "ELE001"
    sz2.tipus = "Szemelyauto"
    sz2.berleti_dij = 22000
    sz2.valto = "m"
    sz2.meghajtas = "b"
    sz2.csomagter = "k"
    sz2.ferohely = 7
    ac.add_auto(sz2)

    t1 = Teherauto()
    t1.rendszam = "TRK999"
    t1.tipus = "Teherauto"
    t1.berleti_dij = 30000
    t1.teherbiras = 1500
    t1.meghajtas = "d"
    ac.add_auto(t1)


    # bérlések:
    ac.rent_auto("ABC123", "2026-06-01", "123456AB")
    ac.rent_auto("ELE001", "2026-06-02", "654321CD")
    ac.rent_auto("TRK999", "2026-06-03", "111111EF")
    ac.rent_auto("ABC123", "2026-06-04", "222222GH")


def main():
    ac = Autokolcsonzo("GS4I9E Kölcsönző")
    preload(ac)

    menu = (
        "1) Listázd az autókat\n"
        "2) Autó hozzáadása\n"
        "3) Autó eltávolítása\n"
        "4) Bérlések listázása\n"
        "5) Autó bérlése\n"
        "6) Bérlés törlése\n"
        "0) Kilépés\n"
    )

    while True:
        print("\n--- Autókölcsönző ---")
        print(menu)
        choice = input("Választás: ").strip()
        try:
            if choice == "1":
                for a in ac.list_autos():
                    print(a)
            elif choice == "2":
                kind = input("típus (s)zemély/(t)eher: ").strip().lower()
                while kind not in ['s', 't']:
                
                
                    print("Ismeretlen típus, próbáld újra")
                    kind = input("típus (s)zemély/(t)eher: ").strip().lower()
                if kind == 's':
                    sz = Szemelyauto()
                    valid_input(sz, "rendszam", "rendszám: ")
                    valid_input(sz, "tipus", "típus: ")
                    valid_input(sz, "berleti_dij", "bérleti díj: ")
                    valid_input(sz, "meghajtas", "Az mehajtást meg kell adni (e:elektromos, b:benzines, d:dízel): ")
                    # sz.from_auto(a)
                    valid_input(sz, "valto", "A váltót meg kell adni (a: automata, m: manuális): ")
                    valid_input(sz, "csomagter", "A csomagtér típusát meg kell adni (s: szedán, k: kombi, e: egyterű): ")
                    valid_input(sz, "ferohely", "A férőhelyek számának pozitív egésznek kell lennie: ")
                    ac.add_auto(sz)
                if kind == 't':
                    t = Teherauto()
                    valid_input(t, "rendszam", "rendszám: ")
                    valid_input(t, "tipus", "típus: ")
                    valid_input(t, "berleti_dij", "bérleti díj: ")
                    valid_input(t, "meghajtas", "Az mehajtást meg kell adni (e:elektromos, b:benzines, d:dízel): ")
                    # t.from_auto(a)
                    valid_input(t, "teherbiras", "A teherbírást meg kell adni: ")
                    ac.add_auto(t)
                print("Autó hozzáadva")
            elif choice == "3":
                rendszam = input("rendszám törléshez: ").strip()
                ac.remove_auto(rendszam)
                print("Eltávolítva")
            elif choice == "4":
                for b in ac.list_rentals():
                    print(b)
            elif choice == "5":
                rendszam = input("rendszám: ").strip()
                datum = input("kezdő dátum (YYYY-MM-DD): ").strip()
                szig = input("szig (8 chars): ").strip()
                dij = ac.rent_auto(rendszam, datum, szig)
                print(f"Bérleti díj: {dij}")
            elif choice == "6":
                rendszam = input("rendszám: ").strip()
                datum = input("kezdő dátum (YYYY-MM-DD): ").strip()
                szig = input("szig: ").strip()
                ac.cancel_rental(rendszam, datum, szig)
                print("Törölve")
            elif choice == "0":
                print("Viszlát")
                break
            else:
                print("Ismeretlen választás")
        except Exception as e:
            print("Error:", e)


if __name__ == '__main__':
    main()