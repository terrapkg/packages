project pkg {
	arches=["x86_64"]
	rpm {
		spec = "dkms-xone-nightly.spec"
	}
	labels {
		nightly = 1
		mock = 1
		group = "xone-nightly"
	}
}
