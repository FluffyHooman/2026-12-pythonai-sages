---
url: https://python3.info/machine-learning/svm/support-vector-machines.html
---

# Support Vector Machines

```pycon



```

## TL;DR
* Jeden z najbardziej popularnych algorytmów Machine Learning
* Dzieli :term:`vector space` za pomocą linii
* Wyszukuje linię taką linię, która ma największy margines pomiędzy wszystkimi punktami tzw. :term:`best separating hyperplane`
* Dla nieznanego punktu sprawdza po której stronie krzywej się znajduje i na podstawie tego określa przynależność
* Linia prosta jest najprostszym przypadkiem
* Może się okazać, że konieczne będzie przeprowadzenie bardzo skomplikowanej krzywej
* Jeżeli dane są zgrupowane w wielowymiarowej przestrzeni, trzeba będzie użyć zbioru

```pycon



```

## Charakterystyka algorytmu

```pycon



```

## Przeznaczenie

```pycon



```

## Zalety algorytmu
* Guaranteed Optimality: Due to the nature of Convex Optimization, the solution is guaranteed to be the global minimum not a local minimum.

```pycon



```

## Wady algorytmu
* In Natural Language Processing, structured representations of text yield better performances. Sadly, SVMs can not accommodate such structures(word embeddings) and are used through Bag-of-Words representation which loses sequentially information and leads to worse performance.

```pycon



```

## Opis algorytmu

```pycon



```

## Definicja intuicyjna

```pycon



```

## Definicja formalna
* Tą metodą wykonuje się regresję i klasyfikację, konstruując nieliniowe granice decyzyjne.
* Istnieje kilka typów wektorów nośnych, z różnymi funkcjami bazowymi:

```pycon



```

## Support Vector Machines (Kernels)
* :math:`f(x) = B0 + sum(ai * (x,xi))`

```pycon



```

## Linear Kernel SVM
* :math:`K(x, xi) = sum(x * xi)`

```pycon



```

## Polynomial Kernel SVM
* :math:`K(x,xi) = 1 + sum(x * xi)^d`

```pycon



```

## Radial Kernel SVM
* :math:`K(x,xi) = exp(-gamma * sum((x - xi^2))`

```pycon



```

## Przykłady praktyczne

```pycon



```

## Przykład wykorzystania ``sklearn``

```pycon



```

## Przygotowanie do przykładów

```pycon



```

## Motivating Support Vector Machines

```pycon



```

## Maximizing the Margin

```pycon



```

## Fitting a Support Vector Machine

```pycon



```

## Going further: Kernel Methods

```pycon



```

