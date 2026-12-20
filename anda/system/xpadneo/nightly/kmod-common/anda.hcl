project pkg {
        arches = ["x86_64"]
	rpm {
		spec = "xpadneo-nightly.spec"
	}
	labels {
		nightly = 4
		group = "xpadneo-nightly"
	}
}
