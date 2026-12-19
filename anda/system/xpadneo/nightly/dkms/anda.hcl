project pkg {
        arches = ["x86_64"]
	rpm {
		spec = "dkms-xpadneo-nightly.spec"
	}
	labels {
		nightly = 4
		mock = 1
		group = "xpadneo-nightly"
	}
}
