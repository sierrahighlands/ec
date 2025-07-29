# Makefile (quick-fix version)
.PHONY: all clean

EXE_DIR = ./solvers
EXES    = solver versionDemo helmholtz logoDrawString protonet-tester compression

all:
	@rm -f data/geom/logoDrawString
	dune build $(addprefix $(EXE_DIR)/,$(addsuffix .exe,$(EXES)))
	@for x in $(EXES); do \
	  cp _build/default/$(EXE_DIR)/$$x.exe $$x ; \
	done
	@ln -sf ../../logoDrawString data/geom/logoDrawString

# wipes _build, promoted files, .merlin,
clean:
	dune clean
	rm -f $(EXES) data/geom/logoDrawString
