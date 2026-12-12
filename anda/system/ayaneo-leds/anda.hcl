project pkg {
	arches = ["x86_64"]
	rpm {
		spec = "ayaneo-leds-kmod.spec"
	}
	labels {
		mock = 1
		nightly = 4
	}
}
