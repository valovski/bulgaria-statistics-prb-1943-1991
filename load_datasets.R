# Quick R loader for:
# Statistical Dataset Collection of the People's Republic of Bulgaria (1943-1991)
#
# Usage:
#   source("load_datasets.R")
#   list_tables()
#   mp <- load_master_panel()
#   df <- load_table("okruzi_01_28_okruzi_panel_1960_1986")

list_tables <- function(root = ".") {
  mp <- file.path(root, "datasets", "01_national_time_series", "prb_master_panel_1943_1991.csv")
  tbls <- sort(Sys.glob(file.path(root, "datasets", "0*", "tables", "*.csv")))
  files <- c(mp[file.exists(mp)], tbls)
  data.frame(
    layer = ifelse(basename(files) == "prb_master_panel_1943_1991.csv",
                   "01_national_time_series",
                   basename(dirname(dirname(files)))),
    table = sub("\\.csv$", "", basename(files)),
    path  = files,
    stringsAsFactors = FALSE
  )
}

load_table <- function(name, root = ".") {
  tbls <- list_tables(root)
  key <- sub("\\.csv$", "", name)
  hit <- tbls$path[tbls$table == key]
  if (length(hit) == 0) stop(paste("Table not found:", name))
  read.csv(hit[1], fileEncoding = "UTF-8", na.strings = "", stringsAsFactors = FALSE)
}

load_master_panel <- function(root = ".") {
  read.csv(file.path(root, "datasets", "01_national_time_series", "prb_master_panel_1943_1991.csv"),
           fileEncoding = "UTF-8", na.strings = "", stringsAsFactors = FALSE)
}
