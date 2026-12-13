project pkg {
        arches = ["x86_64"]
	rpm {
		spec = "dkms-ryzen_smu.spec"
	}
	labels {
		nightly = 2
		group = "ryzen_smu"
	}
}
