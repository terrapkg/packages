project pkg {
	arches=["x86_64"]
	rpm {
		spec = "dkms-xonedo-nightly.spec"
	}
	labels {
		nightly = 2
		mock = 1
		group = "xonedo-nightly"
	}
}
