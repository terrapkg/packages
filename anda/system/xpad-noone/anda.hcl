project pkg {
        arches = ["x86_64"]
	rpm {
		spec = "xpad-noone-kmod.spec"
	}
	labels {
		mock = 1
	    nightly = 3
	}
}
