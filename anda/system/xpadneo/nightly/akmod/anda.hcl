project pkg {
	rpm {
		spec = "xpadneo-nightly-kmod.spec"
	}
	labels {
		nightly = 4
		mock = 1
		group = "xpadneo-nightly"
	}
}
