project pkg {
	arches = ["x86_64"]
	rpm {
		spec = "nct6687d.spec"
	}
	labels {
		nightly = 3
		group = "nct6687d"
	}
}
