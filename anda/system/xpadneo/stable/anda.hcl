project pkg {
        arches = ["x86_64"]
	rpm {
		spec = "xpadneo-kmod.spec"
	}
	labels {
		mock = 1
	}
}
