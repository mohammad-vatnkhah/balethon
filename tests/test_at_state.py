import unittest
from types import SimpleNamespace

from balethon.conditions.at_state import AtState
from balethon.states import State, StateGroup, StateMachine


class Form(StateGroup):
    NAME = State()
    AGE = State()


class AtStateTests(unittest.IsolatedAsyncioTestCase):
    async def test_matches_state_group_member(self):
        machine = StateMachine(state_group=Form)
        self.addCleanup(machine.connection.close)
        machine[123] = Form.NAME

        condition = AtState(Form.NAME, machine)
        event = SimpleNamespace(author=SimpleNamespace(id=123))

        self.assertIs(machine[123], Form.NAME)
        self.assertTrue(await condition.process(None, event))

    async def test_matches_string_state_without_state_group(self):
        machine = StateMachine()
        self.addCleanup(machine.connection.close)
        machine[123] = "NAME"

        condition = AtState("NAME", machine)
        event = SimpleNamespace(author=SimpleNamespace(id=123))

        self.assertTrue(await condition.process(None, event))

    async def test_missing_state_does_not_match(self):
        machine = StateMachine(state_group=Form)
        self.addCleanup(machine.connection.close)

        condition = AtState(Form.NAME, machine)
        event = SimpleNamespace(author=SimpleNamespace(id=123))

        self.assertFalse(await condition.process(None, event))


if __name__ == "__main__":
    unittest.main()
