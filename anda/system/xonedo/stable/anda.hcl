project pkg {
               arches = ["x86_64"]
	rpm {
		spec = "xonedo-kmod.spec"
	}
	labels {
		mock = 1
	}
}
