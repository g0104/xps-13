from xps13.main import main


def test_main_prints(capsys):
    main()
    captured = capsys.readouterr()
    assert "Hello from xps13!" in captured.out
