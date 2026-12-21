project pkg {
        arches = ["x86_64"]
	rpm {
		spec = "dkms-xpad-noone.spec"
	}
	labels {
		nightly = 3
		mock = 1
		group = "xpad-noone"
	}
}
