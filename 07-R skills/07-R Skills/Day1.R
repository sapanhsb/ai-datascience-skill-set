# Discrete Frequency Table

x <- mtcars$cyl
freq  <- table(x)                        # counts
rel   <- prop.table(freq)                # relative frequency
disc  <- data.frame(
  Value    = names(freq),
  Freq     = as.vector(freq),
  RelFreq  = round(as.vector(rel), 3),
  Percent  = round(100 * as.vector(rel), 1)
)
disc

#Continuous Frequency Table Equal WIdth

x <- iris$Sepal.Length
# Choose breaks (width = 0.5)
breaks_eq <- seq(floor(min(x)), ceiling(max(x)), by = 0.5)

bins_eq <- cut(x, breaks = breaks_eq, right = FALSE, include.lowest = TRUE)
freq_eq <- table(bins_eq)

eq_tab <- data.frame(
  Class     = names(freq_eq),
  Freq      = as.vector(freq_eq),
  RelFreq   = round(as.vector(prop.table(freq_eq)), 3)
)
eq_tab

#Continuous frequency table – unequal width

breaks_un <- c(4, 5, 5.5, 6, 6.5, 7, 8)   # custom, uneven widths
bins_un   <- cut(x, breaks = breaks_un, right = FALSE, include.lowest = TRUE)
freq_un   <- table(bins_un)

width <- diff(breaks_un)
un_tab <- data.frame(
  Class        = names(freq_un),
  Freq         = as.vector(freq_un),
  Width        = width,
  FreqDensity  = round(as.vector(freq_un) / width, 2)   # use for histograms
)
un_tab
# Histogram with unequal widths (plots density correctly)
hist(x, breaks = breaks_un, right = FALSE, main = "Unequal-width histogram")

#Cumulative frequency table

cum_tab <- transform(eq_tab,
                     CumFreq    = cumsum(Freq),
                     CumRelFreq = round(cumsum(RelFreq), 3),
                     CumPercent = round(100 * cumsum(Freq) / sum(Freq), 1)
)
cum_tab
# Ogive (cumulative frequency polygon)
ub <- breaks_eq[-1]                         # upper class boundaries
plot(c(min(breaks_eq), ub), c(0, cum_tab$CumFreq), type = "b",
     xlab = "Sepal Length", ylab = "Cumulative frequency", main = "Ogive")

#Recoding (like SPSS "Recode into different variable")

library(dplyr)
recode <- function(iris, recode) {
  # (a) Recode categories
  iris$Species_code <- recode(as.character(iris$Species),
                              setosa = "S", versicolor = "Ve", virginica = "Vi")
  
  # (b) Recode numeric ranges into groups
  iris <- iris %>%
    mutate(Size = case_when(
      Sepal.Length < 5.5 ~ "Small",
      Sepal.Length < 6.5 ~ "Medium",
      TRUE               ~ "Large"
    ),
    Size = factor(Size, levels = c("Small","Medium","Large")))
  
  table(iris$Size)
}

