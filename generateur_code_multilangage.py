"""Génère un corpus de code multi-langage pour l'entraînement du modèle.

Tous les programmes ci-dessous ont été écrits pour ce projet. Pour chaque
langage, un programme idiomatique couvre variables et types, conditions,
boucles, fonctions, classes ou équivalent, listes, dictionnaires/maps,
gestion d'erreurs et un algorithme (fibonacci, tri ou recherche). Des
variations combinatoires déterministes (noms, valeurs, messages) multiplient
le corpus sans copier-coller identique.

Sortie : data/code_multilangage.txt, blocs étiquetés « ### code <langage> ».
Bibliothèque standard uniquement, graine fixe : résultat reproductible.
"""

import random
from collections import Counter
from pathlib import Path

RACINE = Path(__file__).parent
VARIATIONS_PAR_LANGAGE = 16

NOMS = ["dilan", "marie", "karim", "sofia", "lucas", "emma", "hugo", "lea",
        "noah", "jade", "louis", "mia", "raphael", "chloe", "gabriel", "anna"]
MESSAGES = ["bonjour le monde", "bienvenue dans le programme",
            "apprendre a coder", "le code fonctionne",
            "bonjour a tous", "premier programme reussi",
            "la pratique rend meilleur", "coder chaque jour",
            "un pas apres l'autre", "la curiosite fait avancer",
            "tester puis corriger", "petit programme grand progres",
            "bonjour depuis le terminal", "le resultat arrive",
            "continuer a apprendre", "bravo pour cet essai"]
FONCTIONS = ["calculer_total", "analyser_valeurs", "preparer_resultat",
             "traiter_donnees", "evaluer_score", "resumer_nombres",
             "verifier_valeurs", "compter_elements", "mesurer_progres",
             "organiser_resultat", "examiner_liste", "produire_bilan",
             "controler_donnees", "additionner_valeurs",
             "classer_elements", "presenter_resultat"]
FONCTIONS_CAMEL = ["calculerTotal", "analyserValeurs", "preparerResultat",
                   "traiterDonnees", "evaluerScore", "resumerNombres",
                   "verifierValeurs", "compterElements", "mesurerProgres",
                   "organiserResultat", "examinerListe", "produireBilan",
                   "controlerDonnees", "additionnerValeurs",
                   "classerElements", "presenterResultat"]
CLASSES = ["Compte", "Bibliotheque", "Inventaire", "Registre", "Catalogue",
           "Gestionnaire", "Collection", "Archive", "Repertoire", "Journal",
           "Atelier", "Boutique", "Equipe", "Projet", "Carnet", "Dossier"]

MODELES: dict[str, str] = {}

MODELES["python"] = '''# Programme Python : variables, classe, erreurs et algorithmes
from dataclasses import dataclass, field


@dataclass
class __CLASSE__:
    proprietaire: str
    solde: float = 0.0
    operations: list = field(default_factory=list)

    def deposer(self, montant: float) -> None:
        if montant <= 0:
            raise ValueError("montant positif requis")
        self.solde += montant
        self.operations.append(montant)


def fibonacci(n: int) -> list:
    suite = [0, 1]
    while len(suite) < n:
        suite.append(suite[-1] + suite[-2])
    return suite[:n]


def __FONCTION__(valeurs: list) -> dict:
    total = sum(valeurs)
    return {"total": total, "moyenne": total / len(valeurs) if valeurs else 0}


def main() -> None:
    nom = "__NOM__"
    age = __AGE__
    message = "__MESSAGE__"
    nombres = [5, 2, 9, 1, 7, __VALEUR__]
    infos = {"nom": nom, "age": age, "actif": age >= 18}
    print(message, infos)
    for nombre in sorted(nombres):
        if nombre > __SEUIL__:
            print("grand nombre :", nombre)
    compte = __CLASSE__(nom, 100.0)
    try:
        compte.deposer(50)
        compte.deposer(-10)
    except ValueError as erreur:
        print("erreur attrapee :", erreur)
    print("solde :", compte.solde)
    print("fibonacci :", fibonacci(10))
    print(__FONCTION__(nombres))


if __name__ == "__main__":
    main()
'''

MODELES["javascript"] = '''// Programme JavaScript : variables, classe, erreurs et algorithmes
class __CLASSE__ {
  constructor(proprietaire, solde = 0) {
    this.proprietaire = proprietaire;
    this.solde = solde;
    this.operations = [];
  }
  deposer(montant) {
    if (montant <= 0) throw new Error("montant positif requis");
    this.solde += montant;
    this.operations.push(montant);
  }
}

function fibonacci(n) {
  const suite = [0, 1];
  while (suite.length < n) suite.push(suite.at(-1) + suite.at(-2));
  return suite.slice(0, n);
}

const __FONCTION_CAMEL__ = (valeurs) => {
  const total = valeurs.reduce((somme, v) => somme + v, 0);
  return { total, moyenne: valeurs.length ? total / valeurs.length : 0 };
};

function main() {
  const nom = "__NOM__";
  const age = __AGE__;
  const message = "__MESSAGE__";
  const nombres = [5, 2, 9, 1, 7, __VALEUR__];
  const infos = { nom, age, actif: age >= 18 };
  console.log(message, infos);
  for (const nombre of [...nombres].sort((a, b) => a - b)) {
    if (nombre > __SEUIL__) console.log("grand nombre :", nombre);
  }
  const compte = new __CLASSE__(nom, 100);
  try {
    compte.deposer(50);
    compte.deposer(-10);
  } catch (erreur) {
    console.log("erreur attrapee :", erreur.message);
  }
  console.log("solde :", compte.solde);
  console.log("fibonacci :", fibonacci(10));
  console.log(__FONCTION_CAMEL__(nombres));
}

main();
'''

MODELES["typescript"] = '''// Programme TypeScript : types, classe, erreurs et algorithmes
interface Infos {
  nom: string;
  age: number;
  actif: boolean;
}

class __CLASSE__ {
  private operations: number[] = [];
  constructor(private proprietaire: string, private solde: number = 0) {}
  deposer(montant: number): void {
    if (montant <= 0) throw new Error("montant positif requis");
    this.solde += montant;
    this.operations.push(montant);
  }
  lireSolde(): number {
    return this.solde;
  }
}

function fibonacci(n: number): number[] {
  const suite: number[] = [0, 1];
  while (suite.length < n) suite.push(suite[suite.length - 1] + suite[suite.length - 2]);
  return suite.slice(0, n);
}

function __FONCTION_CAMEL__(valeurs: number[]): { total: number; moyenne: number } {
  const total = valeurs.reduce((somme, v) => somme + v, 0);
  return { total, moyenne: valeurs.length ? total / valeurs.length : 0 };
}

const nom: string = "__NOM__";
const age: number = __AGE__;
const message: string = "__MESSAGE__";
const nombres: number[] = [5, 2, 9, 1, 7, __VALEUR__];
const infos: Infos = { nom, age, actif: age >= 18 };
console.log(message, infos);
for (const nombre of [...nombres].sort((a, b) => a - b)) {
  if (nombre > __SEUIL__) console.log("grand nombre :", nombre);
}
const compte = new __CLASSE__(nom, 100);
try {
  compte.deposer(50);
  compte.deposer(-10);
} catch (erreur) {
  console.log("erreur attrapee :", (erreur as Error).message);
}
console.log("solde :", compte.lireSolde());
console.log("fibonacci :", fibonacci(10));
console.log(__FONCTION_CAMEL__(nombres));
'''

MODELES["java"] = '''// Programme Java : variables, classe, erreurs et algorithmes
import java.util.*;

public class Programme {
    static class __CLASSE__ {
        private final String proprietaire;
        private double solde;
        private final List<Double> operations = new ArrayList<>();

        __CLASSE__(String proprietaire, double solde) {
            this.proprietaire = proprietaire;
            this.solde = solde;
        }

        void deposer(double montant) {
            if (montant <= 0) throw new IllegalArgumentException("montant positif requis");
            solde += montant;
            operations.add(montant);
        }

        double lireSolde() { return solde; }
    }

    static List<Integer> fibonacci(int n) {
        List<Integer> suite = new ArrayList<>(List.of(0, 1));
        while (suite.size() < n) {
            suite.add(suite.get(suite.size() - 1) + suite.get(suite.size() - 2));
        }
        return suite.subList(0, n);
    }

    static Map<String, Double> __FONCTION_CAMEL__(List<Integer> valeurs) {
        double total = valeurs.stream().mapToInt(Integer::intValue).sum();
        Map<String, Double> resultat = new HashMap<>();
        resultat.put("total", total);
        resultat.put("moyenne", valeurs.isEmpty() ? 0 : total / valeurs.size());
        return resultat;
    }

    public static void main(String[] args) {
        String nom = "__NOM__";
        int age = __AGE__;
        String message = "__MESSAGE__";
        List<Integer> nombres = new ArrayList<>(List.of(5, 2, 9, 1, 7, __VALEUR__));
        Map<String, Object> infos = Map.of("nom", nom, "age", age, "actif", age >= 18);
        System.out.println(message + " " + infos);
        Collections.sort(nombres);
        for (int nombre : nombres) {
            if (nombre > __SEUIL__) System.out.println("grand nombre : " + nombre);
        }
        __CLASSE__ compte = new __CLASSE__(nom, 100.0);
        try {
            compte.deposer(50);
            compte.deposer(-10);
        } catch (IllegalArgumentException erreur) {
            System.out.println("erreur attrapee : " + erreur.getMessage());
        }
        System.out.println("solde : " + compte.lireSolde());
        System.out.println("fibonacci : " + fibonacci(10));
        System.out.println(__FONCTION_CAMEL__(nombres));
    }
}
'''

MODELES["c"] = '''/* Programme C : variables, structure, erreurs et algorithmes */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

typedef struct {
    char proprietaire[32];
    double solde;
} __CLASSE__;

int deposer(__CLASSE__ *compte, double montant) {
    if (montant <= 0) return -1; /* code d'erreur */
    compte->solde += montant;
    return 0;
}

void fibonacci(int n, int *suite) {
    suite[0] = 0;
    if (n > 1) suite[1] = 1;
    for (int i = 2; i < n; i++) suite[i] = suite[i - 1] + suite[i - 2];
}

int comparer(const void *a, const void *b) {
    return *(const int *)a - *(const int *)b;
}

double __FONCTION__(const int *valeurs, int taille) {
    double total = 0;
    for (int i = 0; i < taille; i++) total += valeurs[i];
    return taille ? total / taille : 0;
}

int main(void) {
    const char *nom = "__NOM__";
    int age = __AGE__;
    const char *message = "__MESSAGE__";
    int nombres[] = {5, 2, 9, 1, 7, __VALEUR__};
    int taille = (int)(sizeof nombres / sizeof nombres[0]);
    printf("%s : %s, %d ans, actif=%d\\n", message, nom, age, age >= 18);
    qsort(nombres, taille, sizeof(int), comparer);
    for (int i = 0; i < taille; i++) {
        if (nombres[i] > __SEUIL__) printf("grand nombre : %d\\n", nombres[i]);
    }
    __CLASSE__ compte;
    strncpy(compte.proprietaire, nom, sizeof compte.proprietaire - 1);
    compte.proprietaire[sizeof compte.proprietaire - 1] = '\\0';
    compte.solde = 100.0;
    if (deposer(&compte, 50) != 0) printf("erreur de depot\\n");
    if (deposer(&compte, -10) != 0) printf("erreur attrapee : montant refuse\\n");
    printf("solde : %.2f\\n", compte.solde);
    int suite[10];
    fibonacci(10, suite);
    printf("fibonacci :");
    for (int i = 0; i < 10; i++) printf(" %d", suite[i]);
    printf("\\nmoyenne : %.2f\\n", __FONCTION__(nombres, taille));
    return 0;
}
'''

MODELES["cpp"] = '''// Programme C++ : variables, classe, erreurs et algorithmes
#include <algorithm>
#include <iostream>
#include <map>
#include <numeric>
#include <stdexcept>
#include <string>
#include <vector>

class __CLASSE__ {
public:
    __CLASSE__(std::string proprietaire, double solde)
        : proprietaire_(std::move(proprietaire)), solde_(solde) {}
    void deposer(double montant) {
        if (montant <= 0) throw std::invalid_argument("montant positif requis");
        solde_ += montant;
        operations_.push_back(montant);
    }
    double solde() const { return solde_; }
private:
    std::string proprietaire_;
    double solde_;
    std::vector<double> operations_;
};

std::vector<int> fibonacci(int n) {
    std::vector<int> suite{0, 1};
    while (static_cast<int>(suite.size()) < n) {
        suite.push_back(suite[suite.size() - 1] + suite[suite.size() - 2]);
    }
    suite.resize(n);
    return suite;
}

std::map<std::string, double> __FONCTION__(const std::vector<int>& valeurs) {
    double total = std::accumulate(valeurs.begin(), valeurs.end(), 0.0);
    return {{"total", total},
            {"moyenne", valeurs.empty() ? 0 : total / valeurs.size()}};
}

int main() {
    std::string nom = "__NOM__";
    int age = __AGE__;
    std::string message = "__MESSAGE__";
    std::vector<int> nombres{5, 2, 9, 1, 7, __VALEUR__};
    std::map<std::string, std::string> infos{{"nom", nom}, {"actif", age >= 18 ? "oui" : "non"}};
    std::cout << message << " " << infos["nom"] << " " << age << "\\n";
    std::sort(nombres.begin(), nombres.end());
    for (int nombre : nombres) {
        if (nombre > __SEUIL__) std::cout << "grand nombre : " << nombre << "\\n";
    }
    __CLASSE__ compte(nom, 100.0);
    try {
        compte.deposer(50);
        compte.deposer(-10);
    } catch (const std::invalid_argument& erreur) {
        std::cout << "erreur attrapee : " << erreur.what() << "\\n";
    }
    std::cout << "solde : " << compte.solde() << "\\n";
    std::cout << "fibonacci :";
    for (int valeur : fibonacci(10)) std::cout << " " << valeur;
    std::cout << "\\ntotal : " << __FONCTION__(nombres)["total"] << "\\n";
    return 0;
}
'''

MODELES["csharp"] = '''// Programme C# : variables, classe, erreurs et algorithmes
using System;
using System.Collections.Generic;
using System.Linq;

class __CLASSE__
{
    public string Proprietaire { get; }
    public double Solde { get; private set; }
    private readonly List<double> operations = new();

    public __CLASSE__(string proprietaire, double solde)
    {
        Proprietaire = proprietaire;
        Solde = solde;
    }

    public void Deposer(double montant)
    {
        if (montant <= 0) throw new ArgumentException("montant positif requis");
        Solde += montant;
        operations.Add(montant);
    }
}

class Programme
{
    static List<int> Fibonacci(int n)
    {
        var suite = new List<int> { 0, 1 };
        while (suite.Count < n) suite.Add(suite[^1] + suite[^2]);
        return suite.Take(n).ToList();
    }

    static Dictionary<string, double> __FONCTION_PASCAL__(List<int> valeurs)
    {
        double total = valeurs.Sum();
        return new Dictionary<string, double>
        {
            ["total"] = total,
            ["moyenne"] = valeurs.Count == 0 ? 0 : total / valeurs.Count
        };
    }

    static void Main()
    {
        string nom = "__NOM__";
        int age = __AGE__;
        string message = "__MESSAGE__";
        var nombres = new List<int> { 5, 2, 9, 1, 7, __VALEUR__ };
        var infos = new Dictionary<string, object>
            { ["nom"] = nom, ["age"] = age, ["actif"] = age >= 18 };
        Console.WriteLine($"{message} {infos["nom"]} {age}");
        nombres.Sort();
        foreach (int nombre in nombres)
            if (nombre > __SEUIL__) Console.WriteLine($"grand nombre : {nombre}");
        var compte = new __CLASSE__(nom, 100.0);
        try
        {
            compte.Deposer(50);
            compte.Deposer(-10);
        }
        catch (ArgumentException erreur)
        {
            Console.WriteLine($"erreur attrapee : {erreur.Message}");
        }
        Console.WriteLine($"solde : {compte.Solde}");
        Console.WriteLine("fibonacci : " + string.Join(" ", Fibonacci(10)));
        Console.WriteLine("total : " + __FONCTION_PASCAL__(nombres)["total"]);
    }
}
'''

MODELES["go"] = '''// Programme Go : variables, structure, erreurs et algorithmes
package main

import (
	"errors"
	"fmt"
	"sort"
)

type __CLASSE__ struct {
	Proprietaire string
	Solde        float64
	Operations   []float64
}

func (c *__CLASSE__) Deposer(montant float64) error {
	if montant <= 0 {
		return errors.New("montant positif requis")
	}
	c.Solde += montant
	c.Operations = append(c.Operations, montant)
	return nil
}

func fibonacci(n int) []int {
	suite := []int{0, 1}
	for len(suite) < n {
		suite = append(suite, suite[len(suite)-1]+suite[len(suite)-2])
	}
	return suite[:n]
}

func __FONCTION_CAMEL__(valeurs []int) map[string]float64 {
	total := 0
	for _, v := range valeurs {
		total += v
	}
	moyenne := 0.0
	if len(valeurs) > 0 {
		moyenne = float64(total) / float64(len(valeurs))
	}
	return map[string]float64{"total": float64(total), "moyenne": moyenne}
}

func main() {
	nom := "__NOM__"
	age := __AGE__
	message := "__MESSAGE__"
	nombres := []int{5, 2, 9, 1, 7, __VALEUR__}
	infos := map[string]interface{}{"nom": nom, "age": age, "actif": age >= 18}
	fmt.Println(message, infos)
	sort.Ints(nombres)
	for _, nombre := range nombres {
		if nombre > __SEUIL__ {
			fmt.Println("grand nombre :", nombre)
		}
	}
	compte := &__CLASSE__{Proprietaire: nom, Solde: 100}
	if err := compte.Deposer(50); err != nil {
		fmt.Println("erreur :", err)
	}
	if err := compte.Deposer(-10); err != nil {
		fmt.Println("erreur attrapee :", err)
	}
	fmt.Println("solde :", compte.Solde)
	fmt.Println("fibonacci :", fibonacci(10))
	fmt.Println(__FONCTION_CAMEL__(nombres))
}
'''

MODELES["rust"] = '''// Programme Rust : variables, structure, erreurs et algorithmes
use std::collections::HashMap;

struct __CLASSE__ {
    proprietaire: String,
    solde: f64,
    operations: Vec<f64>,
}

impl __CLASSE__ {
    fn nouveau(proprietaire: &str, solde: f64) -> Self {
        Self { proprietaire: proprietaire.to_string(), solde, operations: Vec::new() }
    }
    fn deposer(&mut self, montant: f64) -> Result<(), String> {
        if montant <= 0.0 {
            return Err("montant positif requis".to_string());
        }
        self.solde += montant;
        self.operations.push(montant);
        Ok(())
    }
}

fn fibonacci(n: usize) -> Vec<u64> {
    let mut suite = vec![0, 1];
    while suite.len() < n {
        let suivant = suite[suite.len() - 1] + suite[suite.len() - 2];
        suite.push(suivant);
    }
    suite.truncate(n);
    suite
}

fn __FONCTION__(valeurs: &[i32]) -> HashMap<String, f64> {
    let total: i32 = valeurs.iter().sum();
    let moyenne = if valeurs.is_empty() { 0.0 } else { total as f64 / valeurs.len() as f64 };
    HashMap::from([("total".to_string(), total as f64),
                   ("moyenne".to_string(), moyenne)])
}

fn main() {
    let nom = "__NOM__";
    let age: u32 = __AGE__;
    let message = "__MESSAGE__";
    let mut nombres = vec![5, 2, 9, 1, 7, __VALEUR__];
    let infos = HashMap::from([("nom", nom), ("actif", if age >= 18 { "oui" } else { "non" })]);
    println!("{} {:?} {}", message, infos, age);
    nombres.sort();
    for nombre in &nombres {
        if *nombre > __SEUIL__ {
            println!("grand nombre : {}", nombre);
        }
    }
    let mut compte = __CLASSE__::nouveau(nom, 100.0);
    if let Err(erreur) = compte.deposer(allocateur, 50.0) {
        println!("erreur : {}", erreur);
    }
    match compte.deposer(allocateur, -10.0) {
        Ok(()) => println!("depot accepte"),
        Err(erreur) => println!("erreur attrapee : {}", erreur),
    }
    println!("solde : {} ({})", compte.solde, compte.proprietaire);
    println!("fibonacci : {:?}", fibonacci(10));
    println!("{:?}", __FONCTION__(&nombres));
}
'''

MODELES["php"] = '''<?php
// Programme PHP : variables, classe, erreurs et algorithmes
declare(strict_types=1);

class __CLASSE__ {
    private array $operations = [];
    public function __construct(
        private string $proprietaire,
        private float $solde = 0.0
    ) {}
    public function deposer(float $montant): void {
        if ($montant <= 0) {
            throw new InvalidArgumentException("montant positif requis");
        }
        $this->solde += $montant;
        $this->operations[] = $montant;
    }
    public function solde(): float {
        return $this->solde;
    }
}

function fibonacci(int $n): array {
    $suite = [0, 1];
    while (count($suite) < $n) {
        $suite[] = $suite[count($suite) - 1] + $suite[count($suite) - 2];
    }
    return array_slice($suite, 0, $n);
}

function __FONCTION_CAMEL__(array $valeurs): array {
    $total = array_sum($valeurs);
    return ["total" => $total,
            "moyenne" => $valeurs ? $total / count($valeurs) : 0];
}

$nom = "__NOM__";
$age = __AGE__;
$message = "__MESSAGE__";
$nombres = [5, 2, 9, 1, 7, __VALEUR__];
$infos = ["nom" => $nom, "age" => $age, "actif" => $age >= 18];
echo $message . " " . $infos["nom"] . " " . $age . PHP_EOL;
sort($nombres);
foreach ($nombres as $nombre) {
    if ($nombre > __SEUIL__) {
        echo "grand nombre : $nombre" . PHP_EOL;
    }
}
$compte = new __CLASSE__($nom, 100.0);
try {
    $compte->deposer(50);
    $compte->deposer(-10);
} catch (InvalidArgumentException $erreur) {
    echo "erreur attrapee : " . $erreur->getMessage() . PHP_EOL;
}
echo "solde : " . $compte->solde() . PHP_EOL;
echo "fibonacci : " . implode(" ", fibonacci(10)) . PHP_EOL;
print_r(__FONCTION_CAMEL__($nombres));
'''

MODELES["ruby"] = '''# Programme Ruby : variables, classe, erreurs et algorithmes
class __CLASSE__
  attr_reader :solde

  def initialize(proprietaire, solde = 0.0)
    @proprietaire = proprietaire
    @solde = solde
    @operations = []
  end

  def deposer(montant)
    raise ArgumentError, "montant positif requis" if montant <= 0

    @solde += montant
    @operations << montant
  end
end

def fibonacci(n)
  suite = [0, 1]
  suite << suite[-1] + suite[-2] while suite.length < n
  suite.first(n)
end

def __FONCTION__(valeurs)
  total = valeurs.sum
  { total: total, moyenne: valeurs.empty? ? 0 : total.to_f / valeurs.length }
end

nom = "__NOM__"
age = __AGE__
message = "__MESSAGE__"
nombres = [5, 2, 9, 1, 7, __VALEUR__]
infos = { nom: nom, age: age, actif: age >= 18 }
puts "#{message} #{infos}"
nombres.sort.each do |nombre|
  puts "grand nombre : #{nombre}" if nombre > __SEUIL__
end
compte = __CLASSE__.new(nom, 100.0)
begin
  compte.deposer(50)
  compte.deposer(-10)
rescue ArgumentError => erreur
  puts "erreur attrapee : #{erreur.message}"
end
puts "solde : #{compte.solde}"
puts "fibonacci : #{fibonacci(10).join(' ')}"
puts __FONCTION__(nombres).inspect
'''

MODELES["swift"] = '''// Programme Swift : variables, classe, erreurs et algorithmes
import Foundation

enum ErreurDepot: Error {
    case montantInvalide
}

class __CLASSE__ {
    let proprietaire: String
    private(set) var solde: Double
    private var operations: [Double] = []

    init(proprietaire: String, solde: Double = 0) {
        self.proprietaire = proprietaire
        self.solde = solde
    }

    func deposer(_ montant: Double) throws {
        guard montant > 0 else { throw ErreurDepot.montantInvalide }
        solde += montant
        operations.append(montant)
    }
}

func fibonacci(_ n: Int) -> [Int] {
    var suite = [0, 1]
    while suite.count < n {
        suite.append(suite[suite.count - 1] + suite[suite.count - 2])
    }
    return Array(suite.prefix(n))
}

func __FONCTION_CAMEL__(_ valeurs: [Int]) -> [String: Double] {
    let total = Double(valeurs.reduce(0, +))
    return ["total": total,
            "moyenne": valeurs.isEmpty ? 0 : total / Double(valeurs.count)]
}

let nom = "__NOM__"
let age = __AGE__
let message = "__MESSAGE__"
let nombres = [5, 2, 9, 1, 7, __VALEUR__]
let infos: [String: Any] = ["nom": nom, "age": age, "actif": age >= 18]
print(message, infos)
for nombre in nombres.sorted() where nombre > __SEUIL__ {
    print("grand nombre :", nombre)
}
let compte = __CLASSE__(proprietaire: nom, solde: 100)
do {
    try compte.deposer(50)
    try compte.deposer(-10)
} catch {
    print("erreur attrapee :", error)
}
print("solde :", compte.solde)
print("fibonacci :", fibonacci(10))
print(__FONCTION_CAMEL__(nombres))
'''

MODELES["kotlin"] = '''// Programme Kotlin : variables, classe, erreurs et algorithmes
class __CLASSE__(val proprietaire: String, var solde: Double = 0.0) {
    private val operations = mutableListOf<Double>()

    fun deposer(montant: Double) {
        require(montant > 0) { "montant positif requis" }
        solde += montant
        operations.add(montant)
    }
}

fun fibonacci(n: Int): List<Int> {
    val suite = mutableListOf(0, 1)
    while (suite.size < n) {
        suite.add(suite[suite.size - 1] + suite[suite.size - 2])
    }
    return suite.take(n)
}

fun __FONCTION_CAMEL__(valeurs: List<Int>): Map<String, Double> {
    val total = valeurs.sum().toDouble()
    return mapOf(
        "total" to total,
        "moyenne" to if (valeurs.isEmpty()) 0.0 else total / valeurs.size
    )
}

fun main() {
    val nom = "__NOM__"
    val age = __AGE__
    val message = "__MESSAGE__"
    val nombres = listOf(5, 2, 9, 1, 7, __VALEUR__)
    val infos = mapOf("nom" to nom, "age" to age, "actif" to (age >= 18))
    println("$message $infos")
    for (nombre in nombres.sorted()) {
        if (nombre > __SEUIL__) println("grand nombre : $nombre")
    }
    val compte = __CLASSE__(nom, 100.0)
    try {
        compte.deposer(allocateur, 50.0)
        compte.deposer(allocateur, -10.0)
    } catch (erreur: IllegalArgumentException) {
        println("erreur attrapee : ${erreur.message}")
    }
    println("solde : ${compte.solde}")
    println("fibonacci : ${fibonacci(10)}")
    println(__FONCTION_CAMEL__(nombres))
}
'''

MODELES["scala"] = '''// Programme Scala : variables, classe, erreurs et algorithmes
import scala.collection.mutable.ListBuffer
import scala.util.{Failure, Success, Try}

class __CLASSE__(val proprietaire: String, var solde: Double = 0.0) {
  private val operations = ListBuffer.empty[Double]

  def deposer(montant: Double): Unit = {
    require(montant > 0, "montant positif requis")
    solde += montant
    operations += montant
  }
}

object Programme {
  def fibonacci(n: Int): List[Int] = {
    val suite = ListBuffer(0, 1)
    while (suite.size < n) {
      suite += suite(suite.size - 1) + suite(suite.size - 2)
    }
    suite.take(n).toList
  }

  def __FONCTION_CAMEL__(valeurs: List[Int]): Map[String, Double] = {
    val total = valeurs.sum.toDouble
    Map("total" -> total,
        "moyenne" -> (if (valeurs.isEmpty) 0.0 else total / valeurs.size))
  }

  def main(args: Array[String]): Unit = {
    val nom = "__NOM__"
    val age = __AGE__
    val message = "__MESSAGE__"
    val nombres = List(5, 2, 9, 1, 7, __VALEUR__)
    val infos = Map("nom" -> nom, "age" -> age, "actif" -> (age >= 18))
    println(s"$message $infos")
    for (nombre <- nombres.sorted if nombre > __SEUIL__) {
      println(s"grand nombre : $nombre")
    }
    val compte = new __CLASSE__(nom, 100.0)
    Try {
      compte.deposer(allocateur, 50.0)
      compte.deposer(allocateur, -10.0)
    } match {
      case Success(_) => println("depots reussis")
      case Failure(erreur) => println(s"erreur attrapee : ${erreur.getMessage}")
    }
    println(s"solde : ${compte.solde}")
    println(s"fibonacci : ${fibonacci(10)}")
    println(__FONCTION_CAMEL__(nombres))
  }
}
'''

MODELES["haskell"] = '''-- Programme Haskell : types, enregistrement, erreurs et algorithmes
import Data.List (sort)
import qualified Data.Map.Strict as Map

data __CLASSE__ = __CLASSE__
  { proprietaire :: String
  , solde :: Double
  , operations :: [Double]
  } deriving (Show)

deposer :: Double -> __CLASSE__ -> Either String __CLASSE__
deposer montant compte
  | montant <= 0 = Left "montant positif requis"
  | otherwise = Right compte
      { solde = solde compte + montant
      , operations = operations compte ++ [montant]
      }

fibonacci :: Int -> [Integer]
fibonacci n = take n suite
  where
    suite = 0 : 1 : zipWith (+) suite (tail suite)

__FONCTION_CAMEL__ :: [Int] -> Map.Map String Double
__FONCTION_CAMEL__ valeurs = Map.fromList
  [ ("total", total)
  , ("moyenne", if null valeurs then 0 else total / fromIntegral (length valeurs))
  ]
  where
    total = fromIntegral (sum valeurs)

main :: IO ()
main = do
  let nom = "__NOM__"
      age = __AGE__ :: Int
      message = "__MESSAGE__"
      nombres = [5, 2, 9, 1, 7, __VALEUR__]
      infos = Map.fromList [("nom", nom), ("actif", if age >= 18 then "oui" else "non")]
  putStrLn (message ++ " " ++ show infos ++ " " ++ show age)
  mapM_ (\\nombre -> putStrLn ("grand nombre : " ++ show nombre))
        (filter (> __SEUIL__) (sort nombres))
  let compte = __CLASSE__ nom 100.0 []
  case deposer 50 compte >>= deposer (-10) of
    Left erreur -> putStrLn ("erreur attrapee : " ++ erreur)
    Right nouveau -> putStrLn ("solde : " ++ show (solde nouveau))
  putStrLn ("fibonacci : " ++ show (fibonacci 10))
  print (__FONCTION_CAMEL__ nombres)
'''

MODELES["lua"] = '''-- Programme Lua : variables, table-objet, erreurs et algorithmes
local __CLASSE__ = {}
__CLASSE__.__index = __CLASSE__

function __CLASSE__.nouveau(proprietaire, solde)
  return setmetatable({
    proprietaire = proprietaire,
    solde = solde or 0,
    operations = {}
  }, __CLASSE__)
end

function __CLASSE__:deposer(montant)
  if montant <= 0 then
    error("montant positif requis")
  end
  self.solde = self.solde + montant
  table.insert(self.operations, montant)
end

local function fibonacci(n)
  local suite = {0, 1}
  while #suite < n do
    suite[#suite + 1] = suite[#suite] + suite[#suite - 1]
  end
  while #suite > n do table.remove(suite) end
  return suite
end

local function __FONCTION__(valeurs)
  local total = 0
  for _, valeur in ipairs(valeurs) do total = total + valeur end
  return { total = total,
           moyenne = #valeurs > 0 and total / #valeurs or 0 }
end

local nom = "__NOM__"
local age = __AGE__
local message = "__MESSAGE__"
local nombres = {5, 2, 9, 1, 7, __VALEUR__}
local infos = { nom = nom, age = age, actif = age >= 18 }
print(message, infos.nom, infos.age, infos.actif)
table.sort(nombres)
for _, nombre in ipairs(nombres) do
  if nombre > __SEUIL__ then print("grand nombre :", nombre) end
end
local compte = __CLASSE__.nouveau(nom, 100)
local ok, erreur = pcall(function()
  compte:deposer(50)
  compte:deposer(-10)
end)
if not ok then print("erreur attrapee :", erreur) end
print("solde :", compte.solde)
print("fibonacci :", table.concat(fibonacci(10), " "))
local resultat = __FONCTION__(nombres)
print("total :", resultat.total, "moyenne :", resultat.moyenne)
'''

MODELES["perl"] = '''#!/usr/bin/env perl
# Programme Perl : variables, package-objet, erreurs et algorithmes
use strict;
use warnings;

package __CLASSE__;

sub new {
    my ($classe, $proprietaire, $solde) = @_;
    return bless {
        proprietaire => $proprietaire,
        solde => $solde // 0,
        operations => [],
    }, $classe;
}

sub deposer {
    my ($self, $montant) = @_;
    die "montant positif requis\\n" if $montant <= 0;
    $self->{solde} += $montant;
    push @{ $self->{operations} }, $montant;
}

sub solde { return $_[0]->{solde}; }

package main;

sub fibonacci {
    my ($n) = @_;
    my @suite = (0, 1);
    push @suite, $suite[-1] + $suite[-2] while @suite < $n;
    return @suite[0 .. $n - 1];
}

sub __FONCTION__ {
    my (@valeurs) = @_;
    my $total = 0;
    $total += $_ for @valeurs;
    return { total => $total,
             moyenne => @valeurs ? $total / @valeurs : 0 };
}

my $nom = "__NOM__";
my $age = __AGE__;
my $message = "__MESSAGE__";
my @nombres = (5, 2, 9, 1, 7, __VALEUR__);
my %infos = (nom => $nom, age => $age, actif => $age >= 18 ? 1 : 0);
print "$message $infos{nom} $infos{age}\\n";
for my $nombre (sort { $a <=> $b } @nombres) {
    print "grand nombre : $nombre\\n" if $nombre > __SEUIL__;
}
my $compte = __CLASSE__->new($nom, 100);
eval {
    $compte->deposer(50);
    $compte->deposer(-10);
};
print "erreur attrapee : $@" if $@;
print "solde : ", $compte->solde, "\\n";
print "fibonacci : ", join(" ", fibonacci(10)), "\\n";
my $resultat = __FONCTION__(@nombres);
print "total : $resultat->{total} moyenne : $resultat->{moyenne}\\n";
'''

MODELES["r"] = '''# Programme R : variables, liste-objet, erreurs et algorithmes
nouveau_compte <- function(proprietaire, solde = 0) {
  compte <- new.env()
  compte$proprietaire <- proprietaire
  compte$solde <- solde
  compte$operations <- numeric(0)
  compte
}

deposer <- function(compte, montant) {
  if (montant <= 0) stop("montant positif requis")
  compte$solde <- compte$solde + montant
  compte$operations <- c(compte$operations, montant)
  invisible(compte)
}

fibonacci <- function(n) {
  suite <- c(0, 1)
  while (length(suite) < n) {
    suite <- c(suite, suite[length(suite)] + suite[length(suite) - 1])
  }
  suite[seq_len(n)]
}

__FONCTION__ <- function(valeurs) {
  total <- sum(valeurs)
  list(total = total,
       moyenne = if (length(valeurs) == 0) 0 else total / length(valeurs))
}

nom <- "__NOM__"
age <- __AGE__
message <- "__MESSAGE__"
nombres <- c(5, 2, 9, 1, 7, __VALEUR__)
infos <- list(nom = nom, age = age, actif = age >= 18)
cat(message, infos$nom, infos$age, "\\n")
for (nombre in sort(nombres)) {
  if (nombre > __SEUIL__) cat("grand nombre :", nombre, "\\n")
}
compte <- nouveau_compte(nom, 100)
resultat <- tryCatch({
  deposer(compte, 50)
  deposer(compte, -10)
  "depots reussis"
}, error = function(erreur) {
  paste("erreur attrapee :", conditionMessage(erreur))
})
cat(resultat, "\\n")
cat("solde :", compte$solde, "\\n")
cat("fibonacci :", fibonacci(10), "\\n")
print(__FONCTION__(nombres))
'''

MODELES["sql"] = '''-- Programme SQL : tables, conditions, jointures et agrégations
-- Exemple pour SQLite / PostgreSQL, adapte selon le moteur utilise.
DROP TABLE IF EXISTS operations;
DROP TABLE IF EXISTS comptes;

CREATE TABLE comptes (
    id INTEGER PRIMARY KEY,
    proprietaire TEXT NOT NULL,
    age INTEGER CHECK (age >= 0),
    solde REAL NOT NULL DEFAULT 0
);

CREATE TABLE operations (
    id INTEGER PRIMARY KEY,
    compte_id INTEGER NOT NULL REFERENCES comptes(id),
    montant REAL NOT NULL CHECK (montant <> 0),
    libelle TEXT NOT NULL
);

INSERT INTO comptes (id, proprietaire, age, solde) VALUES
    (1, '__NOM__', __AGE__, 100.0),
    (2, 'marie', 31, 250.0),
    (3, 'karim', 17, 40.0);

INSERT INTO operations (compte_id, montant, libelle) VALUES
    (1, 50.0, '__MESSAGE__'),
    (1, __VALEUR__.0, 'depot'),
    (2, 75.0, 'virement'),
    (3, 10.0, 'argent de poche');

-- Mise a jour seulement si le solde reste positif (garde-fou metier)
UPDATE comptes
SET solde = solde + 50
WHERE id = 1 AND solde + 50 >= 0;

SELECT
    c.proprietaire,
    c.age,
    CASE WHEN c.age >= 18 THEN 'majeur' ELSE 'mineur' END AS statut,
    c.solde,
    COUNT(o.id) AS nombre_operations,
    COALESCE(SUM(o.montant), 0) AS total_operations
FROM comptes AS c
LEFT JOIN operations AS o ON o.compte_id = c.id
GROUP BY c.id, c.proprietaire, c.age, c.solde
HAVING c.solde > __SEUIL__
ORDER BY c.solde DESC;

-- Recherche : les comptes dont le proprietaire contient une lettre donnee
SELECT proprietaire, solde
FROM comptes
WHERE proprietaire LIKE '%a%'
ORDER BY proprietaire;

-- Suite de fibonacci avec une requete recursive
WITH RECURSIVE fib(n, a, b) AS (
    SELECT 0, 0, 1
    UNION ALL
    SELECT n + 1, b, a + b FROM fib WHERE n < 10
)
SELECT n, a AS valeur FROM fib;
'''

MODELES["html"] = '''<!DOCTYPE html>
<!-- Page HTML : structure, formulaire, liste et tableau -->
<html lang="fr">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>__MESSAGE__</title>
  <link rel="stylesheet" href="style.css">
</head>
<body>
  <header class="entete">
    <h1>__MESSAGE__</h1>
    <nav>
      <a href="#presentation">Presentation</a>
      <a href="#resultats">Resultats</a>
      <a href="#contact">Contact</a>
    </nav>
  </header>

  <main>
    <section id="presentation" class="carte">
      <h2>Bonjour __NOM__</h2>
      <p>Age indique : <strong>__AGE__ ans</strong>.</p>
      <p data-seuil="__SEUIL__">Les valeurs superieures au seuil sont mises en avant.</p>
      <ul class="nombres">
        <li>5</li>
        <li>2</li>
        <li>9</li>
        <li>__VALEUR__</li>
      </ul>
    </section>

    <section id="resultats" class="carte">
      <h2>Resultats</h2>
      <table>
        <thead>
          <tr><th>Nom</th><th>Score</th><th>Statut</th></tr>
        </thead>
        <tbody>
          <tr><td>__NOM__</td><td>__VALEUR__</td><td>actif</td></tr>
          <tr><td>marie</td><td>12</td><td>actif</td></tr>
        </tbody>
      </table>
    </section>

    <section id="contact" class="carte">
      <h2>Contact</h2>
      <form method="post" action="/envoyer">
        <label for="nom">Nom</label>
        <input id="nom" name="nom" type="text" required value="__NOM__">
        <label for="message">Message</label>
        <textarea id="message" name="message" rows="4" required></textarea>
        <button type="submit">Envoyer</button>
      </form>
    </section>
  </main>

  <footer>
    <p>Page generee pour apprendre le HTML semantique.</p>
  </footer>
</body>
</html>
'''

MODELES["css"] = '''/* Feuille CSS : variables, mise en page, composants et responsive */
:root {
  --couleur-principale: #2563eb;
  --couleur-fond: #f8fafc;
  --couleur-texte: #1e293b;
  --rayon: 12px;
  --espace: 1rem;
}

* {
  box-sizing: border-box;
}

body {
  margin: 0;
  font-family: system-ui, sans-serif;
  background: var(--couleur-fond);
  color: var(--couleur-texte);
  line-height: 1.6;
}

.entete {
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding: var(--espace) calc(var(--espace) * 2);
  background: var(--couleur-principale);
  color: white;
}

.entete nav a {
  color: inherit;
  margin-left: var(--espace);
  text-decoration: none;
}

.entete nav a:hover,
.entete nav a:focus {
  text-decoration: underline;
}

main {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(260px, 1fr));
  gap: var(--espace);
  max-width: 1100px;
  margin: 0 auto;
  padding: calc(var(--espace) * 2);
}

.carte {
  background: white;
  border: 1px solid #e2e8f0;
  border-radius: var(--rayon);
  padding: calc(var(--espace) * 1.5);
  box-shadow: 0 4px 16px rgb(15 23 42 / 8%);
}

.carte h2 {
  margin-top: 0;
  color: var(--couleur-principale);
}

.nombres {
  display: flex;
  flex-wrap: wrap;
  gap: 0.5rem;
  list-style: none;
  padding: 0;
}

.nombres li {
  padding: 0.25rem 0.75rem;
  border-radius: 999px;
  background: #dbeafe;
}

table {
  width: 100%;
  border-collapse: collapse;
}

th, td {
  padding: 0.5rem;
  border-bottom: 1px solid #e2e8f0;
  text-align: left;
}

input, textarea, button {
  width: 100%;
  margin: 0.25rem 0 1rem;
  padding: 0.65rem;
  border-radius: 8px;
  font: inherit;
}

button {
  border: 0;
  background: var(--couleur-principale);
  color: white;
  cursor: pointer;
}

@media (max-width: 640px) {
  .entete {
    flex-direction: column;
    align-items: flex-start;
  }
  main { padding: var(--espace); }
}
'''

MODELES["bash"] = '''#!/usr/bin/env bash
# Programme Bash : variables, fonctions, tableaux et erreurs
set -u

nom="__NOM__"
age=__AGE__
message="__MESSAGE__"
nombres=(5 2 9 1 7 __VALEUR__)
declare -A infos=([nom]="$nom" [age]="$age")

fibonacci() {
    local n="$1" a=0 b=1 suivant i
    for ((i = 0; i < n; i++)); do
        printf '%s ' "$a"
        suivant=$((a + b))
        a=$b
        b=$suivant
    done
    printf '\\n'
}

__FONCTION__() {
    local total=0 valeur
    for valeur in "$@"; do
        total=$((total + valeur))
    done
    printf '%s\\n' "$total"
}

deposer() {
    local montant="$1"
    if (( montant <= 0 )); then
        printf 'montant positif requis\\n' >&2
        return 1
    fi
    solde=$((solde + montant))
}

printf '%s : %s, %s ans\\n' "$message" "${infos[nom]}" "${infos[age]}"
if (( age >= 18 )); then
    printf 'statut : majeur\\n'
else
    printf 'statut : mineur\\n'
fi
mapfile -t nombres_tries < <(printf '%s\\n' "${nombres[@]}" | sort -n)
for nombre in "${nombres_tries[@]}"; do
    if (( nombre > __SEUIL__ )); then
        printf 'grand nombre : %s\\n' "$nombre"
    fi
done
solde=100
deposer 50 || printf 'erreur de depot\\n'
if ! deposer -10; then
    printf 'erreur attrapee : depot refuse\\n'
fi
printf 'solde : %s\\n' "$solde"
printf 'fibonacci : '
fibonacci 10
printf 'total : %s\\n' "$(__FONCTION__ "${nombres[@]}")"
'''

MODELES["powershell"] = '''# Programme PowerShell : variables, classe, erreurs et algorithmes
class __CLASSE__ {
    [string]$Proprietaire
    [double]$Solde
    [System.Collections.Generic.List[double]]$Operations

    __CLASSE__([string]$proprietaire, [double]$solde) {
        $this.Proprietaire = $proprietaire
        $this.Solde = $solde
        $this.Operations = [System.Collections.Generic.List[double]]::new()
    }

    [void] Deposer([double]$montant) {
        if ($montant -le 0) { throw "montant positif requis" }
        $this.Solde += $montant
        $this.Operations.Add($montant)
    }
}

function Get-Fibonacci {
    param([int]$Nombre)
    $suite = [System.Collections.Generic.List[int]]@(0, 1)
    while ($suite.Count -lt $Nombre) {
        $suite.Add($suite[-1] + $suite[-2])
    }
    return $suite.GetRange(0, $Nombre)
}

function __FONCTION_PASCAL__ {
    param([int[]]$Valeurs)
    $total = ($Valeurs | Measure-Object -Sum).Sum
    return @{
        total = $total
        moyenne = if ($Valeurs.Count -eq 0) { 0 } else { $total / $Valeurs.Count }
    }
}

$nom = "__NOM__"
$age = __AGE__
$message = "__MESSAGE__"
$nombres = @(5, 2, 9, 1, 7, __VALEUR__)
$infos = @{ nom = $nom; age = $age; actif = $age -ge 18 }
Write-Output "$message $($infos.nom) $($infos.age)"
foreach ($nombre in ($nombres | Sort-Object)) {
    if ($nombre -gt __SEUIL__) { Write-Output "grand nombre : $nombre" }
}
$compte = [__CLASSE__]::new($nom, 100)
try {
    $compte.Deposer(50)
    $compte.Deposer(-10)
} catch {
    Write-Output "erreur attrapee : $($_.Exception.Message)"
}
Write-Output "solde : $($compte.Solde)"
Write-Output "fibonacci : $((Get-Fibonacci -Nombre 10) -join ' ')"
$resultat = __FONCTION_PASCAL__ -Valeurs $nombres
Write-Output "total : $($resultat.total)"
'''

MODELES["dart"] = '''// Programme Dart : variables, classe, erreurs et algorithmes
class __CLASSE__ {
  final String proprietaire;
  double solde;
  final List<double> operations = [];

  __CLASSE__(this.proprietaire, [this.solde = 0]);

  void deposer(double montant) {
    if (montant <= 0) {
      throw ArgumentError('montant positif requis');
    }
    solde += montant;
    operations.add(montant);
  }
}

List<int> fibonacci(int n) {
  final suite = <int>[0, 1];
  while (suite.length < n) {
    suite.add(suite[suite.length - 1] + suite[suite.length - 2]);
  }
  return suite.take(n).toList();
}

Map<String, double> __FONCTION_CAMEL__(List<int> valeurs) {
  final total = valeurs.fold<int>(0, (somme, v) => somme + v).toDouble();
  return {
    'total': total,
    'moyenne': valeurs.isEmpty ? 0 : total / valeurs.length,
  };
}

void main() {
  final String nom = '__NOM__';
  final int age = __AGE__;
  final String message = '__MESSAGE__';
  final List<int> nombres = [5, 2, 9, 1, 7, __VALEUR__];
  final Map<String, Object> infos = {
    'nom': nom,
    'age': age,
    'actif': age >= 18,
  };
  print('$message $infos');
  final tries = [...nombres]..sort();
  for (final nombre in tries) {
    if (nombre > __SEUIL__) print('grand nombre : $nombre');
  }
  final compte = __CLASSE__(nom, 100);
  try {
    compte.deposer(50);
    compte.deposer(-10);
  } on ArgumentError catch (erreur) {
    print('erreur attrapee : ${erreur.message}');
  }
  print('solde : ${compte.solde}');
  print('fibonacci : ${fibonacci(10)}');
  print(__FONCTION_CAMEL__(nombres));
}
'''

MODELES["elixir"] = '''# Programme Elixir : modules, structures, erreurs et algorithmes
defmodule __CLASSE__ do
  defstruct proprietaire: "", solde: 0.0, operations: []

  def deposer(compte, montant) when montant > 0 do
    {:ok, %{compte | solde: compte.solde + montant,
                     operations: compte.operations ++ [montant]}}
  end

  def deposer(_compte, _montant), do: {:error, "montant positif requis"}
end

defmodule Programme do
  def fibonacci(n), do: fibonacci(n, 0, 1, [])
  defp fibonacci(0, _a, _b, acc), do: Enum.reverse(acc)
  defp fibonacci(n, a, b, acc), do: fibonacci(n - 1, b, a + b, [a | acc])

  def __FONCTION__(valeurs) do
    total = Enum.sum(valeurs)
    moyenne = if valeurs == [], do: 0.0, else: total / length(valeurs)
    %{total: total, moyenne: moyenne}
  end

  def main do
    nom = "__NOM__"
    age = __AGE__
    message = "__MESSAGE__"
    nombres = [5, 2, 9, 1, 7, __VALEUR__]
    infos = %{nom: nom, age: age, actif: age >= 18}
    IO.inspect(infos, label: message)
    nombres
    |> Enum.sort()
    |> Enum.filter(&(&1 > __SEUIL__))
    |> Enum.each(&IO.puts("grand nombre : #{&1}"))
    compte = %__CLASSE__{proprietaire: nom, solde: 100.0}
    compte =
      case __CLASSE__.deposer(compte, 50.0) do
        {:ok, nouveau} -> nouveau
        {:error, _} -> compte
      end
    case __CLASSE__.deposer(compte, -10.0) do
      {:ok, _} -> IO.puts("depot accepte")
      {:error, erreur} -> IO.puts("erreur attrapee : #{erreur}")
    end
    IO.puts("solde : #{compte.solde}")
    IO.inspect(fibonacci(10), label: "fibonacci")
    IO.inspect(__FONCTION__(nombres))
  end
end

Programme.main()
'''

MODELES["julia"] = '''# Programme Julia : variables, structure, erreurs et algorithmes
mutable struct __CLASSE__
    proprietaire::String
    solde::Float64
    operations::Vector{Float64}
end

__CLASSE__(proprietaire::String, solde::Real = 0.0) =
    __CLASSE__(proprietaire, Float64(solde), Float64[])

function deposer!(compte::__CLASSE__, montant::Real)
    montant > 0 || throw(ArgumentError("montant positif requis"))
    compte.solde += montant
    push!(compte.operations, Float64(montant))
    return compte
end

function fibonacci(n::Int)
    suite = [0, 1]
    while length(suite) < n
        push!(suite, suite[end] + suite[end - 1])
    end
    return suite[1:n]
end

function __FONCTION__(valeurs::Vector{Int})
    total = sum(valeurs)
    moyenne = isempty(valeurs) ? 0.0 : total / length(valeurs)
    return Dict("total" => Float64(total), "moyenne" => moyenne)
end

function main()
    nom = "__NOM__"
    age = __AGE__
    message = "__MESSAGE__"
    nombres = [5, 2, 9, 1, 7, __VALEUR__]
    infos = Dict("nom" => nom, "age" => age, "actif" => age >= 18)
    println(message, " ", infos)
    for nombre in sort(nombres)
        if nombre > __SEUIL__
            println("grand nombre : ", nombre)
        end
    end
    compte = __CLASSE__(nom, 100.0)
    try
        deposer!(compte, 50)
        deposer!(compte, -10)
    catch erreur
        println("erreur attrapee : ", sprint(showerror, erreur))
    end
    println("solde : ", compte.solde)
    println("fibonacci : ", fibonacci(10))
    println(__FONCTION__(nombres))
end

main()
'''

MODELES["objectivec"] = '''// Programme Objective-C : variables, classe, erreurs et algorithmes
#import <Foundation/Foundation.h>

@interface __CLASSE__ : NSObject
@property (nonatomic, copy) NSString *proprietaire;
@property (nonatomic) double solde;
@property (nonatomic, strong) NSMutableArray<NSNumber *> *operations;
- (instancetype)initWithProprietaire:(NSString *)proprietaire solde:(double)solde;
- (BOOL)deposer:(double)montant error:(NSError **)error;
@end

@implementation __CLASSE__
- (instancetype)initWithProprietaire:(NSString *)proprietaire solde:(double)solde {
    self = [super init];
    if (self) {
        _proprietaire = [proprietaire copy];
        _solde = solde;
        _operations = [NSMutableArray array];
    }
    return self;
}

- (BOOL)deposer:(double)montant error:(NSError **)error {
    if (montant <= 0) {
        if (error) {
            *error = [NSError errorWithDomain:@"Compte" code:1
                userInfo:@{NSLocalizedDescriptionKey: @"montant positif requis"}];
        }
        return NO;
    }
    self.solde += montant;
    [self.operations addObject:@(montant)];
    return YES;
}
@end

static NSArray<NSNumber *> *Fibonacci(NSUInteger n) {
    NSMutableArray<NSNumber *> *suite = [NSMutableArray arrayWithObjects:@0, @1, nil];
    while (suite.count < n) {
        NSInteger suivant = suite[suite.count - 1].integerValue
                          + suite[suite.count - 2].integerValue;
        [suite addObject:@(suivant)];
    }
    return [suite subarrayWithRange:NSMakeRange(0, n)];
}

static NSDictionary<NSString *, NSNumber *> *__FONCTION_CAMEL__(NSArray<NSNumber *> *valeurs) {
    double total = 0;
    for (NSNumber *valeur in valeurs) total += valeur.doubleValue;
    double moyenne = valeurs.count ? total / valeurs.count : 0;
    return @{@"total": @(total), @"moyenne": @(moyenne)};
}

int main(void) {
    @autoreleasepool {
        NSString *nom = @"__NOM__";
        NSInteger age = __AGE__;
        NSString *message = @"__MESSAGE__";
        NSArray<NSNumber *> *nombres = @[@5, @2, @9, @1, @7, @__VALEUR__];
        NSDictionary *infos = @{@"nom": nom, @"age": @(age),
                                @"actif": @(age >= 18)};
        NSLog(@"%@ %@", message, infos);
        NSArray *tries = [nombres sortedArrayUsingSelector:@selector(compare:)];
        for (NSNumber *nombre in tries) {
            if (nombre.integerValue > __SEUIL__) {
                NSLog(@"grand nombre : %@", nombre);
            }
        }
        __CLASSE__ *compte = [[__CLASSE__ alloc] initWithProprietaire:nom solde:100];
        NSError *erreur = nil;
        [compte deposer:50 error:&erreur];
        if (![compte deposer:-10 error:&erreur]) {
            NSLog(@"erreur attrapee : %@", erreur.localizedDescription);
        }
        NSLog(@"solde : %.2f", compte.solde);
        NSLog(@"fibonacci : %@", Fibonacci(10));
        NSLog(@"%@", __FONCTION_CAMEL__(nombres));
    }
    return 0;
}
'''

MODELES["assembly"] = '''; Programme Assembly x86-64 NASM (Linux) : boucles, conditions, fibonacci
; Assemble : nasm -f elf64 programme.asm && ld programme.o -o programme
section .data
    message db "__MESSAGE__", 10
    longueur_message equ $ - message
    nom db "__NOM__", 10
    longueur_nom equ $ - nom
    nombres dq 5, 2, 9, 1, 7, __VALEUR__
    nombre_elements equ 6
    seuil dq __SEUIL__
    age dq __AGE__

section .bss
    suite resq 10
    tampon resb 32

section .text
    global _start

; Affiche une chaine : rsi = adresse, rdx = longueur
afficher:
    mov rax, 1              ; write
    mov rdi, 1              ; stdout
    syscall
    ret

; Calcule fibonacci(10) dans le tableau suite
fibonacci:
    mov qword [suite], 0
    mov qword [suite + 8], 1
    mov rcx, 2
.boucle:
    cmp rcx, 10
    jae .fin
    mov rax, [suite + rcx*8 - 8]
    add rax, [suite + rcx*8 - 16]
    mov [suite + rcx*8], rax
    inc rcx
    jmp .boucle
.fin:
    ret

; Additionne les nombres superieurs au seuil, resultat dans rax
__FONCTION__:
    xor rax, rax            ; total = 0
    xor rcx, rcx            ; index = 0
.boucle:
    cmp rcx, nombre_elements
    jae .fin
    mov rdx, [nombres + rcx*8]
    cmp rdx, [seuil]
    jbe .suivant            ; ignorer si <= seuil
    add rax, rdx
.suivant:
    inc rcx
    jmp .boucle
.fin:
    ret

_start:
    lea rsi, [rel message]
    mov rdx, longueur_message
    call afficher
    lea rsi, [rel nom]
    mov rdx, longueur_nom
    call afficher
    cmp qword [age], 18
    jb .mineur
    ; majeur : on continue sans message supplementaire
.mineur:
    call fibonacci
    call __FONCTION__
    ; rax contient le total ; code de sortie 0
    mov rax, 60             ; exit
    xor rdi, rdi
    syscall
'''

MODELES["zig"] = '''// Programme Zig : variables, structure, erreurs et algorithmes
const std = @import("std");

const __CLASSE__ = struct {
    proprietaire: []const u8,
    solde: f64,
    operations: std.ArrayList(f64),

    fn deposer(self: *__CLASSE__, allocateur: std.mem.Allocator, montant: f64) !void {
        if (montant <= 0) return error.MontantInvalide;
        self.solde += montant;
        try self.operations.append(allocateur, montant);
    }
};

fn fibonacci(allocateur: std.mem.Allocator, n: usize) ![]u64 {
    var suite = try allocateur.alloc(u64, n);
    if (n > 0) suite[0] = 0;
    if (n > 1) suite[1] = 1;
    var i: usize = 2;
    while (i < n) : (i += 1) {
        suite[i] = suite[i - 1] + suite[i - 2];
    }
    return suite;
}

fn __FONCTION__(valeurs: []const i32) struct { total: i32, moyenne: f64 } {
    var total: i32 = 0;
    for (valeurs) |valeur| total += valeur;
    const moyenne = if (valeurs.len == 0)
        0.0
    else
        @as(f64, @floatFromInt(total)) / @as(f64, @floatFromInt(valeurs.len));
    return .{ .total = total, .moyenne = moyenne };
}

pub fn main() !void {
    var arena = std.heap.ArenaAllocator.init(std.heap.page_allocator);
    defer arena.deinit();
    const allocateur = arena.allocator();

    const nom = "__NOM__";
    const age: u32 = __AGE__;
    const message = "__MESSAGE__";
    var nombres = [_]i32{ 5, 2, 9, 1, 7, __VALEUR__ };
    var infos = std.StringHashMap([]const u8).init(allocateur);
    try infos.put("nom", nom);
    try infos.put("actif", if (age >= 18) "oui" else "non");
    std.debug.print("{s} {s} {d}\\n", .{ message, infos.get("nom").?, age });
    std.mem.sort(i32, &nombres, {}, std.sort.asc(i32));
    for (nombres) |nombre| {
        if (nombre > __SEUIL__) std.debug.print("grand nombre : {d}\\n", .{nombre});
    }
    var compte = __CLASSE__{
        .proprietaire = nom,
        .solde = 100.0,
        .operations = .empty,
    };
    compte.deposer(allocateur, 50.0) catch |erreur| {
        std.debug.print("erreur : {}\\n", .{erreur});
    };
    compte.deposer(allocateur, -10.0) catch |erreur| {
        std.debug.print("erreur attrapee : {}\\n", .{erreur});
    };
    std.debug.print("solde : {d} ({s})\\n", .{ compte.solde, compte.proprietaire });
    const suite = try fibonacci(allocateur, 10);
    std.debug.print("fibonacci : {any}\\n", .{suite});
    const resultat = __FONCTION__(&nombres);
    std.debug.print("total : {d} moyenne : {d}\\n", .{ resultat.total, resultat.moyenne });
}
'''

MODELES["ocaml"] = '''(* Programme OCaml : types, enregistrement, erreurs et algorithmes *)
type compte = {
  proprietaire : string;
  mutable solde : float;
  mutable operations : float list;
}

let deposer compte montant =
  if montant <= 0.0 then Error "montant positif requis"
  else begin
    compte.solde <- compte.solde +. montant;
    compte.operations <- compte.operations @ [montant];
    Ok compte
  end

let fibonacci n =
  let rec boucle restant a b acc =
    if restant = 0 then List.rev acc
    else boucle (restant - 1) b (a + b) (a :: acc)
  in
  boucle n 0 1 []

let __FONCTION__ valeurs =
  let total = List.fold_left (+) 0 valeurs in
  let moyenne =
    if valeurs = [] then 0.0
    else float_of_int total /. float_of_int (List.length valeurs)
  in
  [("total", float_of_int total); ("moyenne", moyenne)]

let () =
  let nom = "__NOM__" in
  let age = __AGE__ in
  let message = "__MESSAGE__" in
  let nombres = [5; 2; 9; 1; 7; __VALEUR__] in
  let infos = [("nom", nom); ("actif", if age >= 18 then "oui" else "non")] in
  Printf.printf "%s %s %d\\n" message (List.assoc "nom" infos) age;
  nombres
  |> List.sort compare
  |> List.filter (fun nombre -> nombre > __SEUIL__)
  |> List.iter (fun nombre -> Printf.printf "grand nombre : %d\\n" nombre);
  let compte = { proprietaire = nom; solde = 100.0; operations = [] } in
  (match deposer compte 50.0 with
   | Ok _ -> ()
   | Error erreur -> Printf.printf "erreur : %s\\n" erreur);
  (match deposer compte (-10.0) with
   | Ok _ -> print_endline "depot accepte"
   | Error erreur -> Printf.printf "erreur attrapee : %s\\n" erreur);
  Printf.printf "solde : %.2f (%s)\\n" compte.solde compte.proprietaire;
  Printf.printf "fibonacci : %s\\n"
    (String.concat " " (List.map string_of_int (fibonacci 10)));
  List.iter
    (fun (cle, valeur) -> Printf.printf "%s : %.2f\\n" cle valeur)
    (__FONCTION__ nombres)
'''

MODELES["erlang"] = '''%% Programme Erlang : modules, maps, erreurs et algorithmes
-module(programme).
-export([main/0, fibonacci/1]).

-record(compte, {proprietaire, solde = 0.0, operations = []}).

deposer(Compte, Montant) when Montant > 0 ->
    {ok, Compte#compte{solde = Compte#compte.solde + Montant,
                       operations = Compte#compte.operations ++ [Montant]}};
deposer(_Compte, _Montant) ->
    {error, "montant positif requis"}.

fibonacci(N) -> fibonacci(N, 0, 1, []).
fibonacci(0, _A, _B, Acc) -> lists:reverse(Acc);
fibonacci(N, A, B, Acc) -> fibonacci(N - 1, B, A + B, [A | Acc]).

__FONCTION__(Valeurs) ->
    Total = lists:sum(Valeurs),
    Moyenne = case Valeurs of
        [] -> 0.0;
        _ -> Total / length(Valeurs)
    end,
    #{total => Total, moyenne => Moyenne}.

main() ->
    Nom = "__NOM__",
    Age = __AGE__,
    Message = "__MESSAGE__",
    Nombres = [5, 2, 9, 1, 7, __VALEUR__],
    Infos = #{nom => Nom, age => Age, actif => Age >= 18},
    io:format("~s ~p~n", [Message, Infos]),
    lists:foreach(
        fun(Nombre) -> io:format("grand nombre : ~p~n", [Nombre]) end,
        [N || N <- lists:sort(Nombres), N > __SEUIL__]),
    Compte0 = #compte{proprietaire = Nom, solde = 100.0},
    {ok, Compte} = deposer(Compte0, 50.0),
    case deposer(Compte, -10.0) of
        {ok, _} -> io:format("depot accepte~n");
        {error, Erreur} -> io:format("erreur attrapee : ~s~n", [Erreur])
    end,
    io:format("solde : ~p~n", [Compte#compte.solde]),
    io:format("fibonacci : ~p~n", [fibonacci(10)]),
    io:format("~p~n", [__FONCTION__(Nombres)]).
'''

MODELES["fsharp"] = '''// Programme F# : types, enregistrement, erreurs et algorithmes
type __CLASSE__ =
    { Proprietaire: string
      Solde: float
      Operations: float list }

let deposer (compte: __CLASSE__) (montant: float) : Result<__CLASSE__, string> =
    if montant <= 0.0 then
        Error "montant positif requis"
    else
        Ok { compte with
               Solde = compte.Solde + montant
               Operations = compte.Operations @ [ montant ] }

let fibonacci (n: int) : int list =
    let rec boucle restant a b acc =
        if restant = 0 then List.rev acc
        else boucle (restant - 1) b (a + b) (a :: acc)
    boucle n 0 1 []

let __FONCTION_CAMEL__ (valeurs: int list) : Map<string, float> =
    let total = valeurs |> List.sum |> float
    Map.ofList
        [ "total", total
          "moyenne",
          if List.isEmpty valeurs then 0.0
          else total / float valeurs.Length ]

[<EntryPoint>]
let main _ =
    let nom = "__NOM__"
    let age = __AGE__
    let message = "__MESSAGE__"
    let nombres = [ 5; 2; 9; 1; 7; __VALEUR__ ]
    let infos =
        Map.ofList [ "nom", nom
                     "actif", if age >= 18 then "oui" else "non" ]
    printfn "%s %A %d" message infos age
    nombres
    |> List.sort
    |> List.filter (fun nombre -> nombre > __SEUIL__)
    |> List.iter (fun nombre -> printfn "grand nombre : %d" nombre)
    let compte0 =
        { Proprietaire = nom
          Solde = 100.0
          Operations = [] }
    let compte =
        match deposer compte0 50.0 with
        | Ok nouveau -> nouveau
        | Error _ -> compte0
    match deposer compte -10.0 with
    | Ok _ -> printfn "depot accepte"
    | Error erreur -> printfn "erreur attrapee : %s" erreur
    printfn "solde : %.2f" compte.Solde
    printfn "fibonacci : %A" (fibonacci 10)
    printfn "%A" (__FONCTION_CAMEL__ nombres)
    0
'''


def variation(modele: str, index: int, rng: random.Random) -> str:
    """Remplace les jetons par des valeurs qui changent à chaque variation."""
    fonction = FONCTIONS[index % len(FONCTIONS)]
    fonction_camel = FONCTIONS_CAMEL[index % len(FONCTIONS_CAMEL)]
    remplacements = {
        "__FONCTION_PASCAL__": fonction_camel[0].upper() + fonction_camel[1:],
        "__FONCTION_CAMEL__": fonction_camel,
        "__FONCTION__": fonction,
        "__CLASSE__": CLASSES[index % len(CLASSES)],
        "__NOM__": NOMS[index % len(NOMS)],
        "__MESSAGE__": MESSAGES[index % len(MESSAGES)],
        "__AGE__": str(rng.randint(15, 65)),
        "__SEUIL__": str(rng.randint(2, 8)),
        "__VALEUR__": str(rng.randint(3, 20)),
    }
    texte = modele
    for jeton, valeur in remplacements.items():
        texte = texte.replace(jeton, valeur)
    return texte


def construire() -> tuple[str, Counter]:
    rng = random.Random(1234)
    blocs: list[str] = []
    tailles: Counter = Counter()
    for langage, modele in MODELES.items():
        for index in range(VARIATIONS_PAR_LANGAGE):
            programme = variation(modele, index, rng)
            bloc = f"### code {langage}\n{programme.rstrip()}\n"
            blocs.append(bloc)
            tailles[langage] += len(bloc)
    rng.shuffle(blocs)
    return "\n".join(blocs), tailles


if __name__ == "__main__":
    corpus, tailles = construire()
    sortie = RACINE / "data" / "code_multilangage.txt"
    sortie.parent.mkdir(exist_ok=True)
    sortie.write_text(corpus, encoding="utf-8")
    print(f"corpus écrit : {sortie}")
    print(f"taille totale : {len(corpus)} caractères")
    print(f"langages : {len(tailles)}")
    for langage in sorted(tailles):
        print(f"  {langage:14s} {tailles[langage]:7d} caractères")
